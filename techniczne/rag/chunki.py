#!/usr/bin/env python3
"""Tnie 16 tekstow o Rosji na chunki w dwoch wariantach.

Wersja: 01.00 · Data: 2026-12-27

A = stale okna po 450 tokenow z zakladka 70, na slepo.
B = cale akapity do 450 tokenow, nigdy przez granice sekcji, ze sciezka naglowkow.
S = cale sekcje (dla wariantu 0, czyli wyszukiwania po tagach).

Limit 450 wynika z modelu multilingual-e5-small, ktory czyta najwyzej 512 tokenow razem
z naglowkiem chunka. Spis dokumentow i kotwic pochodzi z SQL przez publiczne API do odczytu.

    pip install 'tokenizers<1' lxml huggingface_hub
    python chunki.py KATALOG_ROBOCZY      # zapisuje sekcje_sql.json i chunki.json
"""
import json
import os
import re
import statistics as st
import sys
import urllib.request

from huggingface_hub import hf_hub_download
from lxml import html as LH
from tokenizers import Tokenizer

API = "https://piosenki-api.onrender.com/api/content/rosja/explorer"
MODEL = "intfloat/multilingual-e5-small"
ROSJA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "rosja")
LIMIT, ZAKLADKA, SCIEZKA = 450, 70, 50
BLOK = set("p div li ul ol table thead tbody tfoot tr section article main header footer aside "
           "details summary blockquote pre dl dt dd figure figcaption br hr h1 h2 h3 h4 h5 h6 body".split())
POMIN = set("script style nav svg button noscript template select canvas".split())

tk = Tokenizer.from_file(hf_hub_download(MODEL, "tokenizer.json"))
tk.no_truncation()
tk.no_padding()


def enc(t):
    return tk.encode(t, add_special_tokens=False)


def n(t):
    return len(enc(t).ids)


def bloki(path):
    """Zwraca liste (typ, kotwica, tekst); typ to h1..h6 albo 't'."""
    doc = LH.fromstring(open(path, "rb").read(), parser=LH.HTMLParser(encoding="utf-8"))
    out, buf = [], []

    def flush(typ="t", a=None):
        t = re.sub(r"\s+", " ", "".join(buf)).strip()
        buf.clear()
        if t:
            out.append((typ, a, t))

    def walk(e):
        if not isinstance(e.tag, str) or e.tag in POMIN:
            return
        h, b = re.fullmatch("h[1-6]", e.tag), e.tag in BLOK
        if b:
            flush()
        if h:
            buf.append("".join(e.itertext()))
            flush(e.tag, e.get("id"))
            return
        if e.tag == "tr":
            buf.append(" | ".join(re.sub(r"\s+", " ", "".join(c.itertext())).strip()
                                  for c in e if isinstance(c.tag, str)))
            flush()
            return
        buf.append(e.text or "")
        for c in e:
            walk(c)
            buf.append(c.tail or "")
        if b:
            flush()

    walk(doc.find("body"))
    flush()
    return out


def podziel(t, lim):
    """Dzieli za dlugi akapit po zdaniach, a za dlugie zdanie po slowach."""
    r, cur = [], ""
    for z in re.split(r"(?<=[.!?…;:])\s+", t):
        while n(z) > lim:
            k = enc(z).offsets[lim - 1][1]
            k = z.rfind(" ", 0, k) + 1 or k
            if cur:
                r.append(cur)
                cur = ""
            r.append(z[:k].strip())
            z = z[k:]
        if cur and n(cur + " " + z) > lim:
            r.append(cur)
            cur = z
        else:
            cur = (cur + " " + z).strip()
    return r + [cur] if cur else r


def skroc(t):
    o = enc(t).offsets
    return t if len(o) <= SCIEZKA else t[o[-SCIEZKA][0]:]


def main(kat):
    os.makedirs(kat, exist_ok=True)
    with urllib.request.urlopen(API, timeout=120) as f:
        sql = json.load(f)["rows"]
    json.dump(sql, open(os.path.join(kat, "sekcje_sql.json"), "w"), ensure_ascii=False)
    pliki = {int(r["document_id"]): r["source_filename"] for r in sql}
    wyn = []
    for d, plik in sorted(pliki.items()):
        sek, pre = [], []
        for typ, a, t in bloki(os.path.join(ROSJA, plik)):
            if typ != "t":
                sek.append(dict(a=a, t=t, b=[], l=int(typ[1])))
            else:
                (sek[-1]["b"] if sek else pre).append(t)
        baza = {r["anchor"] for r in sql if int(r["document_id"]) == d and r["section_kind"] == "heading"}
        brak = {s["a"] for s in sek} ^ baza
        if brak - {"spis-tresci"}:
            sys.exit(f"Dokument {d}: kotwice HTML i SQL sie roznia: {brak}")
        sek[0]["b"][:0] = pre
        stos = []
        for s in sek:
            while stos and stos[-1][0] >= s["l"]:
                stos.pop()
            stos.append((s["l"], s["t"]))
            s["sc"] = skroc(" > ".join(x[1] for x in stos))
        sek = [s for s in sek if s["a"] != "spis-tresci"]
        txt, gr = "", []
        for s in sek:
            p, tresc = len(txt), "\n".join([s["t"]] + s["b"])
            txt += tresc + "\n"
            gr.append((p, len(txt), s["a"]))
            wyn.append(dict(w="S", d=d, sekcje=[s["a"]], sciezka=s["sc"], tresc=tresc, tok=n(tresc)))
        o, i = enc(txt).offsets, 0
        while True:
            x = o[i:i + LIMIT]
            a, b = x[0][0], x[-1][1]
            wyn.append(dict(w="A", d=d, sekcje=[g[2] for g in gr if g[0] < b and g[1] > a],
                            sciezka=skroc(sek[0]["t"]), tresc=txt[a:b].strip(), tok=len(x)))
            if i + LIMIT >= len(o):
                break
            i += LIMIT - ZAKLADKA
        for s in sek:
            cur = ""
            for c in [y for x in s["b"] for y in (podziel(x, LIMIT) if n(x) > LIMIT else [x])] + [None]:
                if c is None or (cur and n(cur + "\n" + c) > LIMIT):
                    if cur:
                        wyn.append(dict(w="B", d=d, sekcje=[s["a"]], sciezka=s["sc"], tresc=cur, tok=n(cur)))
                    cur = c
                else:
                    cur = (cur + "\n" + c).strip()
    json.dump(wyn, open(os.path.join(kat, "chunki.json"), "w"), ensure_ascii=False)
    for w in "SAB":
        t = [c["tok"] for c in wyn if c["w"] == w]
        print(f"{w}: {len(t)} sztuk, mediana {int(st.median(t))}, min {min(t)}, max {max(t)}, razem {sum(t)} tokenow")


if __name__ == "__main__":
    main(sys.argv[1])
