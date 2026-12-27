#!/usr/bin/env python3
"""Porownuje wyszukiwanie po tagach (0) z chunkami A i B na PYTANIA_TESTOWE.md.

Wersja: 01.01 · Data: 2026-12-27

    pip install sentence-transformers 'tokenizers<1' lxml
    python chunki.py KATALOG_ROBOCZY
    python test_rag.py KATALOG_ROBOCZY [--reranker]

Wektory chunkow sa liczone raz i brane z pliku, dopoki chunki.json sie nie zmieni.
Do katalogu skryptu trafiaja: wektory_pytan.json i WYNIKI_PYTAN.md (pierwsza piatka na pytanie).

Trafienie = w pierwszych pieciu wynikach jest tekst z doslownym cytatem.
Koszt = tokeny do przeczytania od pierwszego wyniku do tego z cytatem wlacznie.
"""
import json
import math
import os
import re
import sys
import time
import unicodedata
from collections import Counter

import numpy as np
import torch
from sentence_transformers import CrossEncoder, SentenceTransformer

MODEL, RERANKER = "intfloat/multilingual-e5-small", "BAAI/bge-reranker-v2-m3"
TU, KANDYDACI, ILE = os.path.dirname(os.path.abspath(__file__)), 20, 5
STOP = set("czy jak jaki ile kto co czemu dlaczego kiedy na po w z i o do sie nie juz moze byc bylo jest ze "
           "to za od skoro nawet wcale moga ma mialo".split())


def slowa(t):
    """Male litery, bez ogonkow, bez slow pustych, obciete do 5 znakow (namiastka odmiany)."""
    t = unicodedata.normalize("NFKD", t.lower().replace("ł", "l"))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return [s[:5] for s in re.findall(r"[a-z0-9]+", t) if s not in STOP and len(s) > 1]


def bm25(dok, pyt, k=1.2, b=0.75):
    tf = [Counter(slowa(x)) for x in dok]
    dl = [sum(t.values()) for t in tf]
    sr, df = sum(dl) / len(dl), Counter(s for t in tf for s in t)
    idf = {s: math.log(1 + (len(dok) - v + .5) / (v + .5)) for s, v in df.items()}
    return np.array([[sum(idf.get(s, 0) * t[s] * (k + 1) / (t[s] + k * (1 - b + b * d / sr))
                          for s in set(slowa(p)) if s in t) for t, d in zip(tf, dl)] for p in pyt])


def pytania():
    md = open(os.path.join(TU, "PYTANIA_TESTOWE.md"), encoding="utf-8").read()
    r = []
    for blok in re.split(r"\n### \d+\. ", md)[1:]:
        r.append((blok.split("\n")[0], re.findall(r"- Cytat: „(.+)”", blok)))
    return r


def main(kat, z_rerankerem):
    wszystko = json.load(open(os.path.join(kat, "chunki.json")))
    sql = {(int(r["document_id"]), r["anchor"]): r for r in json.load(open(os.path.join(kat, "sekcje_sql.json")))}
    pyt = pytania()
    P = [p for p, _ in pyt]
    zb = {"0 tagi": [c for c in wszystko if c["w"] == "S"],
          "A stale": [c for c in wszystko if c["w"] == "A"],
          "B sekcje": [c for c in wszystko if c["w"] == "B"]}
    pola = ("section_title", "description", "keywords_pl", "section_title_en", "description_en", "keywords_en")
    opis = [" ".join(sql[c["d"], c["sekcje"][0]].get(p) or "" for p in pola) for c in zb["0 tagi"]]
    m = SentenceTransformer(MODEL, device="cpu")
    q = m.encode(["query: " + p for p in P], normalize_embeddings=True)
    json.dump({"wersja": "01.00", "data": time.strftime("%Y-%m-%d"), "model": MODEL, "przedrostek": "query: ",
               "pytania": [{"nr": i + 1, "pytanie": p, "wektor": [round(float(x), 6) for x in v]}
                           for i, (p, v) in enumerate(zip(P, q))]},
              open(os.path.join(TU, "wektory_pytan.json"), "w"), ensure_ascii=False)
    oc, teksty = {"0 tagi": bm25(opis, P)}, {"0 tagi": opis}
    for w in ("A stale", "B sekcje"):
        teksty[w] = [c["sciezka"] + "\n" + c["tresc"] for c in zb[w]]
        t0 = time.time()
        wejscie = ["passage: " + t for t in teksty[w]]
        dl = max(len(x) for x in m.tokenizer(wejscie)["input_ids"])
        assert dl <= m.max_seq_length, f"{w}: chunk ma {dl} tokenow, model czyta {m.max_seq_length}"
        plik = os.path.join(kat, f"wektory_{w[0]}.npy")
        if os.path.exists(plik) and os.path.getmtime(plik) > os.path.getmtime(os.path.join(kat, "chunki.json")):
            e = np.load(plik)
            assert len(e) == len(wejscie), plik
            print(f"{w}: {len(e)} gotowych wektorow z pliku")
        else:
            e = m.encode(wejscie, normalize_embeddings=True, batch_size=16)
            np.save(plik, e)
            print(f"{w}: {len(e)} wektorow w {time.time() - t0:.0f} s")
        oc[w] = q @ e.T
    for w in zb:
        assert all(any(c in x["tresc"].replace("\n", " ") for x in zb[w]) for _, cy in pyt for c in cy), w
    # przy remisie w tagach decyduje kolejnosc w tekscie; wynik 0 = brak dopasowania
    kol = {w: [[int(i) for i in np.argsort(-s, kind="stable")[:max(KANDYDACI, 200)] if s[i] > 0] for s in oc[w]] for w in zb}
    top1 = {w: [float(s.max()) for s in oc[w]] for w in zb}
    if z_rerankerem:
        ce = CrossEncoder(RERANKER, device="cpu", max_length=1024, model_kwargs={"dtype": torch.bfloat16})
        for w in list(zb):
            t0 = time.time()
            nowe, sz = [], []
            for p, k in zip(P, kol[w]):
                k = k[:KANDYDACI]
                s = ce.predict([(p, teksty[w][i]) for i in k], batch_size=10) if k else []
                nowe.append([k[j] for j in np.argsort(-np.asarray(s, dtype=float), kind="stable")])
                sz.append(float(max(s, default=0)))
            zb[w + " + reranker"], kol[w + " + reranker"], top1[w + " + reranker"] = zb[w], nowe, sz
            print(f"reranker, {w}: {sum(len(k) for k in nowe)} par w {time.time() - t0:.0f} s", flush=True)
    wyn = {}
    for w in zb:
        r = []
        for (p, cy), k in zip(pyt, kol[w]):
            if not cy:
                continue
            poz = next((j for j, i in enumerate(k) if any(c in zb[w][i]["tresc"].replace("\n", " ") for c in cy)), None)
            r.append(dict(poz=None if poz is None else poz + 1,
                          koszt=None if poz is None else sum(zb[w][i]["tok"] for i in k[:poz + 1]),
                          piatka=sum(zb[w][i]["tok"] for i in k[:ILE])))
        wyn[w] = dict(pytania=r, trafienia=sum(bool(x["poz"] and x["poz"] <= ILE) for x in r),
                      piatka_srednio=round(sum(x["piatka"] for x in r) / len(r)), top1=top1[w])
        print(f"\n{w}: trafienia {wyn[w]['trafienia']}/{len(r)}, piatka srednio {wyn[w]['piatka_srednio']} tokenow")
        print("  pozycja cytatu:", [x["poz"] for x in r])
        print("  koszt dojscia: ", [x["koszt"] for x in r])
        print("  najwyzszy wynik:", [round(x, 3) for x in top1[w]])
    json.dump(wyn, open(os.path.join(kat, "wyniki.json"), "w"), ensure_ascii=False, indent=1)
    with open(os.path.join(TU, "WYNIKI_PYTAN.md"), "w", encoding="utf-8") as f:
        f.write(f"# RAG — co wyszło do pytań\n\nWersja: 01.00 · Data: {time.strftime('%Y-%m-%d')}\n\n"
                "Plik tworzy `test_rag.py`. Pierwsza piątka na pytanie: dokument, sekcja, numer w wariancie.\n"
                "**Gwiazdka** oznacza tekst z cytatem. Wektory pytań: `wektory_pytan.json`.\n")
        for j, (p, cy) in enumerate(pyt):
            f.write(f"\n## {j + 1}. {p}\n\n| Wariant | 1 | 2 | 3 | 4 | 5 |\n|---|---|---|---|---|---|\n")
            for w in zb:
                kom = []
                for i in kol[w][j][:ILE]:
                    c = zb[w][i]
                    kom.append(f"{c['d']} `{c['sekcje'][0]}` nr {i + 1}"
                               + (" **★**" if any(x in c["tresc"].replace("\n", " ") for x in cy) else ""))
                f.write(f"| {w} | " + " | ".join(kom + [""] * (ILE - len(kom))) + " |\n")


if __name__ == "__main__":
    main(sys.argv[1], "--reranker" in sys.argv)
