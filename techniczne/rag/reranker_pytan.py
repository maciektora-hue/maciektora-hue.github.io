#!/usr/bin/env python3
"""Uklada rerankerem wyniki przykladowych pytan ze strony rag/pytania/ (tabela rag_demo_reranked).

Wersja: 01.00 · Data: 2027-01-01

Wejscie to JSON z bazy: po 20 pierwszych fragmentow z wektorow na kazde pytanie, w kolejnosci
i z pominieciami z piosenki/rag_teksty.py (SQL_PYTANIE, LIMIT 20):
[{"question_id": 1, "question": "...", "chunks": [{"chunk_id": 7, "text": "heading_path\\nchunk_text"}]}]
Wyjscie to wiersze tabeli: question_id, chunk_id, vector_rank, score.

    pip install sentence-transformers
    python reranker_pytan.py wejscie.json wyjscie.json
"""
import json
import sys

import torch
from sentence_transformers import CrossEncoder

pytania = json.load(open(sys.argv[1], encoding="utf-8"))
model = CrossEncoder("BAAI/bge-reranker-v2-m3", device="cpu", max_length=1024,
                     model_kwargs={"dtype": torch.bfloat16})
wiersze = []
for p in pytania:
    oceny = model.predict([(p["question"], c["text"]) for c in p["chunks"]], batch_size=10)
    wiersze += [dict(question_id=p["question_id"], chunk_id=c["chunk_id"], vector_rank=i, score=round(float(o), 6))
                for i, (c, o) in enumerate(zip(p["chunks"], oceny), 1)]
json.dump(wiersze, open(sys.argv[2], "w", encoding="utf-8"))
print(len(wiersze), "wierszy")
