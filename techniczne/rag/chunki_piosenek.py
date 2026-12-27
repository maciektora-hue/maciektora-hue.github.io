#!/usr/bin/env python3
"""Dzieli slowa piosenek na chunki dla modelu multilingual-e5-small.

Wersja: 01.00 · Data: 2026-12-27

Tekst do 450 tokenow = jeden chunk. Dluzszy = najmniejsza liczba mozliwie rownych czesci,
cietych miedzy zwrotkami, a gdy tekst nie ma zwrotek, miedzy wersami. Bez zakladki,
powtorzone refreny zostaja. Uzasadnienie: PIOSENKI_PODZIAL.md.

    pip install 'tokenizers<1' huggingface_hub
    python chunki_piosenek.py teksty.json chunki_piosenek.json

Wejscie: [[lyrics_id, lyrics_text, tytul], ...] prosto z SQL. Wyjscie zawiera pozycje znakow
(od 1, jak w SQL), a nie tekst. Slow piosenek nie zapisuj w repozytorium: jest publiczne.
"""
import json
import re
import statistics as st
import sys
from functools import lru_cache

from huggingface_hub import hf_hub_download
from tokenizers import Tokenizer

MODEL, LIMIT = "intfloat/multilingual-e5-small", 450
tk = Tokenizer.from_file(hf_hub_download(MODEL, "tokenizer.json"))
tk.no_truncation()
tk.no_padding()


def n(t):
    return len(tk.encode(t, add_special_tokens=False).ids)


def kawalki(t, przerwa):
    """Pozycje (od, do) niepustych fragmentow miedzy przerwami, bez bialych znakow na brzegach."""
    r, p = [], 0
    for a, b in [m.span() for m in re.finditer(przerwa, t)] + [(len(t), len(t))]:
        x = t[p:a]
        if x.strip():
            r.append((p + len(x) - len(x.lstrip()), p + len(x.rstrip())))
        p = b
    return r


def podziel(t):
    """Zwraca (sposob, [(od, do), ...])."""
    calosc = (len(t) - len(t.lstrip()), len(t.rstrip()))
    if n(t[calosc[0]:calosc[1]]) <= LIMIT:
        return "calosc", [calosc]
    for sposob, przerwa in (("zwrotki", r"\r?\n[ \t]*(?:\r?\n[ \t]*)+"), ("wersy", r"\r?\n")):
        z = kawalki(t, przerwa)
        dl = lru_cache(None)(lambda i, j: n(t[z[i][0]:z[j - 1][1]]))
        if len(z) < 2 or max(dl(i, i + 1) for i in range(len(z))) > LIMIT:
            continue

        @lru_cache(None)
        def naj(i, k):
            """Podzial fragmentow od i na k czesci o najmniejszej mozliwej najdluzszej czesci."""
            if k == 1:
                return dl(i, len(z)), (len(z),)
            return min((max(dl(i, j), naj(j, k - 1)[0]), (j,) + naj(j, k - 1)[1])
                       for j in range(i + 1, len(z) - k + 2))

        for k in range(2, len(z) + 1):
            m, c = naj(0, k)
            if m <= LIMIT:
                return sposob, [(z[a][0], z[b - 1][1]) for a, b in zip((0,) + c, c)]
    sys.exit("Wers dluzszy niz limit, trzeba dopisac regule")


def main(we, wy):
    wyn, ile, sposoby = [], [], []
    for lid, t, tytul in json.load(open(we, encoding="utf-8")):
        sposob, cz = podziel(t)
        ile.append(len(cz))
        sposoby.append(sposob)
        bez = "".join(t[a:b] for a, b in cz)
        assert re.sub(r"\s", "", bez) == re.sub(r"\s", "", t), f"{lid}: zgubiony tekst"
        for i, (a, b) in enumerate(cz, 1):
            wyn.append(dict(lyrics_id=lid, chunk_no=i, chunk_count=len(cz), char_start=a + 1,
                            char_length=b - a, token_count=n(t[a:b]), tytul=tytul))
    json.dump(wyn, open(wy, "w", encoding="utf-8"), ensure_ascii=False)
    czesci = [c["token_count"] for c in wyn if c["chunk_count"] > 1]
    print(f"{len(ile)} tekstow, {len(wyn)} chunkow")
    print("czesci na tekst:", {k: ile.count(k) for k in sorted(set(ile))})
    print("ciecie:", {k: sposoby.count(k) for k in sorted(set(sposoby))})
    print(f"czesci dzielonych tekstow: min {min(czesci)}, mediana {st.median(czesci)}, max {max(czesci)} tokenow")


if __name__ == "__main__":
    main(*sys.argv[1:3])
