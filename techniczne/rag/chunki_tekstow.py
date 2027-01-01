#!/usr/bin/env python3
"""Tnie po sekcjach wszystkie teksty strony poza korpusem o Rosji z chunki.py i liczy wektory.

Wersja: 02.01 · Data: 2027-01-01

Ciecie to wariant B z chunki.py: cale akapity do 450 tokenow, nigdy przez granice sekcji.
Spis dokumentow i kotwic pochodzi z SQL przez publiczne API do odczytu. Stare wersje sa pomijane
same: to dokumenty, ktorych plik w repozytorium jest juz tylko przekierowaniem.

Angielska wersja polskiego tekstu (index-en.html pod tym samym adresem) dostaje ten sam dokument
i te same sekcje co polska; sekcje sa laczone po kolejnosci naglowkow. Jezyk ("j") jest liczony
dla kazdego chunka z jego tresci, bo polskie teksty maja angielskie bibliografie.

Strony, ktorych nie ma w spisie w SQL (d = None), skrypt znajduje sam w repozytorium, razem
z notatkami .md z bledy-AI/. Sutra Serca pochodzi z API, kazda wersja jezykowa osobno.

    pip install 'tokenizers<1' lxml huggingface_hub sentence-transformers numpy
    python chunki_tekstow.py KATALOG_ROBOCZY            # zapisuje chunki_tekstow.json
    python chunki_tekstow.py KATALOG_ROBOCZY --wektory  # to samo i wektory_tekstow.json
"""
import json
import os
import re
import statistics as st
import subprocess
import sys
import urllib.request

from lxml import html as LH

from chunki import BLOK, LIMIT, MODEL, POMIN, n, podziel, skroc

API = "https://piosenki-api.onrender.com/api/content/"
WWW = "https://maciektora-hue.github.io/"
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SPISY = {"spis-tresci", "spis", "spis-sekcji", "table-of-contents"}
# bez tekstu do czytania albo stare wersje i archiwum; przekierowania odpadaja same
POZA = re.compile(r"(osierocone-html|dokumentacja-archiwalna|piosenki/templates|audhd/rownania|niebo|sutra-serca|rag/pytania|piosenki/dwie-odleglosci|piosenki/kropki-i-kreski)/|"
                  r"piosenki/(osie|rodziny|tagi)-sumy\.html|techniczne/(content-explorer|sql-viewer)\.html|"
                  r"audhd/SOL_mapa-sekcji-i-anchorow-audhd\.html|rosja/SOL_mapa-sekcji-z-opisami\.html")
SUTRA = "https://piosenki-api.onrender.com/api/teksty-sanskryckie/sutra-serca"
# sekcje, ktorych nie ma w wersji angielskiej
TYLKO_PL = {54: {"playlisty-sql"}}
RE_EN = re.compile(r"\b(the|and|of|is|that|with|for|are|from|by|this|as|in|not|it)\b")
RE_PL = re.compile(r"\b(w|z|nie|się|na|jest|że|od|o|za|jak|dla|po|czy|ale)\b|[ąęłśćżźń]")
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


def angielska(r):
    """Sciezka angielskiej wersji tekstu albo None."""
    p = os.path.join(REPO, r["canonical_url"].replace(WWW, ""), "index-en.html")
    return (przekierowanie(p) or p) if os.path.exists(p) else None


def jezyk(t, plikowy):
    """Jezyk, ktorego slow jest wiecej; przy remisie jezyk pliku."""
    en, pl = len(RE_EN.findall(t.lower())), len(RE_PL.findall(t.lower()))
    return "en" if en > pl else "pl" if pl > en else plikowy


def jezyk_pliku(path):
    return re.search(r'<html[^>]*lang="(..)', open(path, encoding="utf-8").read())[1]


def sekcje(path, kotwice):
    """Lista sekcji w kolejnosci dokumentu; kotwice=None bierze wszystkie naglowki z id. Kotwica moze stac na naglowku albo na jego kontenerze."""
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
        if kotwice and a in kotwice and not h:
            czeka.append(a)
        if h:
            buf.append("".join(e.itertext()))
            t = re.sub(r"\s*#$", "", czysc())
            a = a if kotwice is None or a in kotwice else czeka.pop() if czeka else None
            if t and (a or kotwice is None):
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
    if not sek and kotwice is None:
        sek = [dict(a=None, t=" ".join(doc.findtext(".//title").split()), b=[], l=1)]
    if sek:
        sek[0]["b"][:0] = pre
    return sek


def potnij(sek, kol, d, sid, plikowy, zr):
    """Chunki jednego tekstu; sid to section_id kolejnych sekcji."""
    stos, wyn = [], []
    for s, numer in zip(sek, sid):
        while stos and stos[-1][0] >= s["l"]:
            stos.pop()
        stos.append((s["l"], s["t"]))
        if s["a"] in SPISY:
            continue
        sc, cur = skroc(" > ".join(x[1] for x in stos)), ""
        for c in [y for x in s["b"] for y in (podziel(x, LIMIT) if n(x) > LIMIT else [x])] + [None]:
            if c is None or (cur and n(cur + "\n" + c) > LIMIT):
                if cur:
                    wyn.append(dict(k=kol, d=d, s=numer, a=s["a"], sciezka=sc, tresc=cur, tok=n(cur),
                                    j=jezyk(cur, plikowy), plik=plikowy, zr=zr))
                cur = c
            else:
                cur = (cur + "\n" + c).strip()
    return wyn


def sekcje_md(path):
    sek = []
    for blok in re.split(r"\n\s*\n|\n(?=#)", open(path, encoding="utf-8").read()):
        m = re.match(r"(#+) +(.*)\n?", blok)
        if m:
            sek.append(dict(a=None, t=m[2].strip(), b=[], l=len(m[1])))
            blok = blok[m.end():]
        if blok.strip():
            if not sek:
                sek.append(dict(a=None, t=os.path.basename(path), b=[], l=1))
            sek[-1]["b"].append(re.sub(r"\s+", " ", blok).strip())
    return sek


def strony(mam):
    """Chunki stron i notatek, ktorych nie ma w spisie dokumentow w SQL."""
    wyn = []
    for f in subprocess.check_output(["git", "-C", REPO, "ls-files"], text=True).split("\n"):
        p, md = os.path.join(REPO, f), re.match(r"bledy-AI/.+/(?!README).*\.md$", f)
        if not (f.endswith(".html") or md) or f in mam or POZA.match(f):
            continue
        if not md and (przekierowanie(p) or os.path.exists(p[:-5] + "-anchory.html")):
            continue
        sek = sekcje_md(p) if md else sekcje(p, None)
        nowe = potnij(sek, "strony", None, [None] * len(sek), "pl" if md else jezyk_pliku(p), f)
        print(f"strony: {len(nowe)} chunkow, {f}")
        wyn += nowe
    return wyn


def sutra():
    with urllib.request.urlopen(SUTRA, timeout=120) as f:
        x = json.load(f)
    wer = [(v["code"], v["label_pl"], "sa" if v["layer"] in ("source", "phonetic") else "pl") for v in x["versions"]]
    wyn = []
    for s in x["segments"]:
        t = [(s["readings"][k]["content"], e, j) for k, e, j in wer if (s["readings"].get(k) or {}).get("content")]
        ty = [w["tibetan_text"] for w in x["tibetan_lines"] if w["segment_ordinal"] == s["ordinal"] and w["tibetan_text"]]
        t += [("\n".join(ty), "Tybetański", "bo")] if ty else []
        tr = [w["transliteration_pl"] for w in x["tibetan_lines"]
              if w["segment_ordinal"] == s["ordinal"] and w["transliteration_pl"]]
        t += [("\n".join(tr), "Tybetański — polski zapis wymowy", "bo")] if tr else []
        t += [(s["note_pl"], "Nota", "pl")] if s["note_pl"] else []
        for tresc, etykieta, j in t:
            for c in podziel(tresc, LIMIT):
                wyn.append(dict(k="strony", d=None, s=None, a=s["slug"], tresc=c, tok=n(c), j=j, plik=j,
                                sciezka=skroc(f"Sutra Serca > {s['heading_pl']} > {etykieta}"), zr="sutra-serca/index.html"))
    print(f"Sutra Serca: {len(wyn)} chunkow")
    return wyn


def main(kat, wektory):
    os.makedirs(kat, exist_ok=True)
    wyn, ang = [], []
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
            nowe = potnij(sek, kol, d, [sid[a] for a in mam], jezyk_pliku(p), os.path.relpath(p, REPO))
            wyn += nowe
            print(f"{kol} {d}: {len(nowe)} chunkow, {os.path.relpath(p, REPO)}")
            p = angielska(rs[0])
            if p:
                pl, en = [s for s in sek if s["a"] not in TYLKO_PL.get(d, ())], sekcje(p, None)
                if [s["l"] for s in pl] != [s["l"] for s in en]:
                    sys.exit(f"Dokument {d}: naglowki wersji polskiej i angielskiej sie roznia")
                nowe = potnij(en, kol, d, [sid[s["a"]] for s in pl], "en", os.path.relpath(p, REPO))
                ang += nowe
                print(f"{kol} {d}: {len(nowe)} chunkow po angielsku, {os.path.relpath(p, REPO)}")
    wyn += ang
    with urllib.request.urlopen(API + "rosja/explorer", timeout=120) as f:
        rosja = {"rosja/" + r["source_filename"] for r in json.load(f)["rows"]}
    wyn += strony({c["zr"] for c in wyn} | rosja) + sutra()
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
