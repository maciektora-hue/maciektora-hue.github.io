#!/usr/bin/env python3
"""Test trafnosci na tekstach spoza Rosji: tagi, wektory po sekcjach i jedno, i drugie z rerankerem.

Wersja: 01.00 · Data: 2027-01-01

    pip install sentence-transformers 'tokenizers<1' lxml
    python chunki_tekstow.py KATALOG_ROBOCZY
    python test_rag_teksty.py KATALOG_ROBOCZY

Pytania: PYTANIA_TESTOWE_TEKSTY.md. Wynik: wyniki_teksty.json w katalogu roboczym.
Tagi to automatyczne dopasowanie slow (BM25) z tytulow, streszczen i slow kluczowych, jak w test_rag.py.
"""
import json
import os
import re
import sys
import time
import urllib.request

import numpy as np
import torch
from sentence_transformers import CrossEncoder, SentenceTransformer

import test_rag as t

t.STOP |= set("the a an of in is it to and or for on at with when what which who why how does do did would "
              "than that this there has have been not".split())
POZA, KOLEKCJE = {38, 59}, ("audhd", "teksty", "piosenki")
API = "https://piosenki-api.onrender.com/api/content/"


def main(kat):
    md = open(os.path.join(t.TU, "PYTANIA_TESTOWE_TEKSTY.md"), encoding="utf-8").read()
    pyt = [(b.split("\n")[0], re.search(r"- Język: (\w+)", b)[1], re.findall(r"- Cytat: „(.+)”", b))
           for b in re.split(r"\n### \d+\. ", md)[1:]]
    sql = {}
    for k in KOLEKCJE:
        for r in json.load(urllib.request.urlopen(API + k + "/explorer", timeout=60))["rows"]:
            sql[int(r["section_id"])] = r
    chunki = [c for c in json.load(open(os.path.join(kat, "chunki_tekstow.json")))
              if c["k"] in KOLEKCJE and c["d"] not in POZA]
    m, t0 = SentenceTransformer(t.MODEL, device="cpu"), time.time()
    e = m.encode(["passage: " + c["sciezka"] + "\n" + c["tresc"] for c in chunki], normalize_embeddings=True, batch_size=16)
    q = m.encode(["query: " + p for p, _, _ in pyt], normalize_embeddings=True)
    print(f"{len(chunki)} chunkow, wektory w {time.time() - t0:.0f} s", flush=True)
    ce = CrossEncoder(t.RERANKER, device="cpu", max_length=1024, model_kwargs={"dtype": torch.bfloat16})
    wyn = []
    for j in ("pl", "en"):
        nr = [i for i, c in enumerate(chunki) if c["j"] == j]
        sek = {}
        for i in nr:
            sek.setdefault((chunki[i]["zr"], chunki[i]["s"]), []).append(chunki[i]["tresc"])
        pola = ("section_title", "description", "keywords_pl") if j == "pl" else ("section_title_en", "description_en", "keywords_en")
        opis = [" ".join(sql[s].get(f) or "" for f in pola) for _, s in sek]
        zb = {"tagi": (opis, [" ".join(x) for x in sek.values()], [f"{z}#{sql[s]['anchor']}" for z, s in sek]),
              "wektory": ([chunki[i]["sciezka"] + "\n" + chunki[i]["tresc"] for i in nr], [chunki[i]["tresc"] for i in nr],
                          [f"{chunki[i]['zr']}#{chunki[i]['a']}" for i in nr])}
        P = [(n, p, c) for n, (p, l, c) in enumerate(pyt) if l == j]
        oc = {"tagi": t.bm25(opis, [p for _, p, _ in P]), "wektory": q[[n for n, _, _ in P]] @ e[nr].T}
        for w, (dok, tresc, gdzie) in zb.items():
            for (n, p, cy), s in zip(P, oc[w]):
                assert not cy or any(c in x.replace("\n", " ") for x in tresc for c in cy), (w, p)
                k = [int(i) for i in np.argsort(-s, kind="stable") if s[i] > 0]
                o = ce.predict([(p, dok[i]) for i in k[:t.KANDYDACI]], batch_size=10) if k else []
                kr = [k[i] for i in np.argsort(-np.asarray(o, dtype=float), kind="stable")]
                for nazwa, kol, top in ((w, k, float(s.max())), (w + " + reranker", kr, float(max(o, default=0)))):
                    poz = next((i + 1 for i, x in enumerate(kol) if any(c in tresc[x].replace("\n", " ") for c in cy)), None)
                    wyn.append(dict(nr=n + 1, j=j, w=nazwa, poz=poz, top=round(top, 4), odp=bool(cy), piatka=[gdzie[x] for x in kol[:5]]))
    json.dump(wyn, open(os.path.join(kat, "wyniki_teksty.json"), "w"), ensure_ascii=False, indent=1)
    for w in dict.fromkeys(x["w"] for x in wyn):
        r = sorted((x for x in wyn if x["w"] == w), key=lambda x: x["nr"])
        o = [x for x in r if x["odp"]]
        for j in ("pl", "en", "razem"):
            z = [x for x in o if j in (x["j"], "razem")]
            print(w, j, "piatka", sum(bool(x["poz"] and x["poz"] <= 5) for x in z), "pierwsze", sum(x["poz"] == 1 for x in z), "z", len(z))
        print("  pozycje", [x["poz"] for x in r], "\n  najwyzsze", [x["top"] for x in r])


if __name__ == "__main__":
    main(sys.argv[1])
