#!/usr/bin/env python3
"""Liczy wektory chunkow z chunki_piosenek.py modelem multilingual-e5-small.

Wersja: 01.00 · Data: 2026-12-27

    pip install sentence-transformers numpy
    python wektory_piosenek.py teksty.json chunki_piosenek.json wektory.json

Wyjscie: [lyrics_id, chunk_no, chunk_count, char_start, char_length, token_count, md5 tekstu,
md5 tytulu, wektor], bez slow i tytulow. Cel w SQL: tabela lyrics_chunks (PIOSENKI_PODZIAL.md).
"""
import hashlib
import json
import sys

from sentence_transformers import SentenceTransformer


def md5(t):
    return hashlib.md5(t.encode()).hexdigest()


def main(teksty, chunki, wy):
    T = {lid: t for lid, t, _ in json.load(open(teksty, encoding="utf-8"))}
    C = json.load(open(chunki, encoding="utf-8"))
    m = SentenceTransformer("intfloat/multilingual-e5-small", device="cpu")
    we = ["passage: " + (c["tytul"] + "\n" if c["tytul"] else "")
          + T[c["lyrics_id"]][c["char_start"] - 1:c["char_start"] - 1 + c["char_length"]] for c in C]
    naj = max(len(x) for x in m.tokenizer(we)["input_ids"])
    assert naj <= m.max_seq_length, f"chunk ma {naj} tokenow, model czyta {m.max_seq_length}"
    e = m.encode(we, normalize_embeddings=True, batch_size=16)
    json.dump([[c["lyrics_id"], c["chunk_no"], c["chunk_count"], c["char_start"], c["char_length"],
                c["token_count"], md5(T[c["lyrics_id"]]), md5(c["tytul"]),
                "[" + ",".join(f"{x:.7g}" for x in v) + "]"] for c, v in zip(C, e)],
              open(wy, "w"), separators=(",", ":"))
    print(f"{len(e)} wektorow, najdluzsze wejscie {naj} tokenow")


if __name__ == "__main__":
    main(*sys.argv[1:4])
