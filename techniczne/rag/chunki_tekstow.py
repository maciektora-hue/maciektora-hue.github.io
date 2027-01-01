#!/usr/bin/env python3
"""Tnie po sekcjach teksty spoza Rosji (audhd, teksty, piosenki) i liczy ich wektory.

Wersja: 01.00 · Data: 2027-01-01

Ciecie to wariant B z chunki.py: cale akapity do 450 tokenow, nigdy przez granice sekcji.
Spis dokumentow i kotwic pochodzi z SQL przez publiczne API do odczytu. Stare wersje sa pomijane
same: to dokumenty, ktorych plik w repozytorium jest juz tylko przekierowaniem.

    pip install 'tokenizers<1' lxml huggingface_hub sentence-transformers numpy
    python chunki_tekstow.py KATALOG_ROBOCZY            # zapisuje chunki_tekstow.json
    python chunki_tekstow.py KATALOG_ROBOCZY --wektory  # to samo i wektory_tekstow.json
"""
import json
import os
import re
import statistics as st
import sys
import urllib.request

from lxml import html as LH

from chunki import BLOK, LIMIT, MODEL, POMIN, n, podziel, skroc

API = "https://piosenki-api.onrender.com/api/content/"
WWW = "https://maciektora-hue.github.io/"
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SPISY = {"spis-tresci", "spis", "spis-sekcji", "table-of-contents"}
KOLEKCJE = ("audhd", "teksty", "piosenki")


def przekierowanie(path):
    """Cel przekierowania albo None, gdy plik jest zwyklym tekstem."""
    m = re.search(r'http-equiv="refresh"[^>]*url=([^"#]+)', open(path, encoding="utf-8").read())
    return os.path.normpath(os.path.join(os.path.dirname(path), m[1])) if m else None


def plik(r):
    """Sciezka tekstu dokumentu albo (None, powod)."""
    nazwa = r["source_filename"]
    adres = os.path.join(REPO, r["canonical_url"].replace(WWW, ""))
    adres = os.path.join(adres, "index.html") if os.path.isdir(adres) else adres
    katalog = os.path.dirname(adres)
    for p in (os.path.join(REPO, nazwa), os.path.join(katalog, nazwa), os.path.join(katalog, "..", nazwa)):
        if os.path.exists(p):
            cel = przekierowanie(p)
            return (None, "stara wersja, przekierowuje do " + os.path.relpath(cel, REPO)) if cel else (p, "")
    cel = przekierowanie(adres)  # plik zmienil nazwe: adres prowadzi do aktualnego
    return (cel, "") if cel and os.path.exists(cel) else (None, "brak pliku")


def sekcje(path, kotwice):
    """Lista sekcji w kolejnosci dokumentu. Kotwica moze stac na naglowku albo na jego kontenerze."""
    doc = LH.fromstring(open(path, "rb").read(), parser=LH.HTMLParser(encoding="utf-8"))
    sek, pre, buf, czeka = [], [], [], []

    def czysc():
        t = re.sub(r"\s+", " ", "".join(buf)).strip()
        buf.clear()
        return t

    def flush():
        t = czysc()
        if t:
            (sek[-1]["b"] if sek else pre).append(t)

    def walk(e):
        if not isinstance(e.tag, str) or e.tag in POMIN:
            return
        h, b, a = re.fullmatch("h[1-6]", e.tag), e.tag in BLOK, e.get("id")
        if b:
            flush()
        if a in kotwice and not h:
            czeka.append(a)
        if h:
            buf.append("".join(e.itertext()))
            t = re.sub(r"\s*#$", "", czysc())
            a = a if a in kotwice else czeka.pop() if czeka else None
            if a:
                sek.append(dict(a=a, t=t, b=[], l=int(e.tag[1])))
            elif t:
                (sek[-1]["b"] if sek else pre).append(t)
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
    if sek:
        sek[0]["b"][:0] = pre
    return sek


def main(kat, wektory):
    os.makedirs(kat, exist_ok=True)
    wyn = []
    for kol in KOLEKCJE:
        with urllib.request.urlopen(API + kol + "/explorer", timeout=120) as f:
            rows = json.load(f)["rows"]
        dok = {}
        for r in rows:
            dok.setdefault(int(r["document_id"]), []).append(r)
        for d, rs in sorted(dok.items()):
            p, powod = plik(rs[0])
            if not p:
                print(f"POMINIETY {d}: {powod}")
                continue
            sid = {r["anchor"]: int(r["section_id"]) for r in rs}
            sek = sekcje(p, set(sid))
            mam = [s["a"] for s in sek]
            if len(mam) != len(set(mam)) or (set(mam) ^ set(sid)) - SPISY:
                sys.exit(f"Dokument {d}: kotwice HTML i SQL sie roznia: {set(sid) ^ set(mam)}")
            stos, ile = [], len(wyn)
            for s in sek:
                while stos and stos[-1][0] >= s["l"]:
                    stos.pop()
                stos.append((s["l"], s["t"]))
                if s["a"] in SPISY:
                    continue
                sc, cur = skroc(" > ".join(x[1] for x in stos)), ""
                for c in [y for x in s["b"] for y in (podziel(x, LIMIT) if n(x) > LIMIT else [x])] + [None]:
                    if c is None or (cur and n(cur + "\n" + c) > LIMIT):
                        if cur:
                            wyn.append(dict(k=kol, d=d, s=sid[s["a"]], a=s["a"], sciezka=sc, tresc=cur, tok=n(cur)))
                        cur = c
                    else:
                        cur = (cur + "\n" + c).strip()
            print(f"{kol} {d}: {len(wyn) - ile} chunkow, {os.path.relpath(p, REPO)}")
    json.dump(wyn, open(os.path.join(kat, "chunki_tekstow.json"), "w"), ensure_ascii=False)
    t = [c["tok"] for c in wyn]
    print(f"Razem {len(t)}, mediana {int(st.median(t))}, min {min(t)}, max {max(t)}, suma {sum(t)} tokenow")
    if wektory:
        from sentence_transformers import SentenceTransformer
        m = SentenceTransformer(MODEL, device="cpu")
        we = ["passage: " + c["sciezka"] + "\n" + c["tresc"] for c in wyn]
        naj = max(len(x) for x in m.tokenizer(we)["input_ids"])
        assert naj <= m.max_seq_length, f"chunk ma {naj} tokenow, model czyta {m.max_seq_length}"
        e = m.encode(we, normalize_embeddings=True, batch_size=16)
        json.dump([[float(f"{x:.7g}") for x in v] for v in e], open(os.path.join(kat, "wektory_tekstow.json"), "w"))
        print(f"{len(e)} wektorow, najdluzsze wejscie {naj} tokenow")


if __name__ == "__main__":
    main(sys.argv[1], "--wektory" in sys.argv[2:])
