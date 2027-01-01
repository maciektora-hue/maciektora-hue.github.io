#!/usr/bin/env python3
"""Liczy wektory gotowych pytan do klikniecia na stronie rag/.

Wersja: 01.00 · Data: 2027-01-01

Pytania ulozyl Claude. To pokaz dzialania, a nie test trafnosci: ten jest w PYTANIA_TESTOWE.md.
Ostatnie pytanie w kazdym jezyku celowo nie ma odpowiedzi w tekstach.
Cel w SQL: tabela rag_demo_questions. Wynik to tylko dane do importu, nie trafia do repozytorium.

    pip install sentence-transformers
    python pytania_strony.py WYNIK.json
"""
import json
import sys

MODEL = "intfloat/multilingual-e5-small"
PYTANIA = {
    "pl": [
        "Dlaczego drożejąca ropa wcale nie ratuje Putina?",
        "Czemu Rosjanie przestali zasłaniać się cywilami na drogach?",
        "Dlaczego ktoś z AuDHD może nie znosić JavaScriptu?",
        "Dlaczego terapia nie działa na alkoholika, który ma ADHD?",
        "Czy lekarz powinien dać AI do napisania notatkę z wizyty?",
        "Czy sztuczna inteligencja naprawdę rozwiązała równania Naviera–Stokesa?",
        "Dlaczego piosenki tworzą krajobraz, a nie osobne szuflady?",
        "Co to znaczy, że forma jest pustką?",
        "Ile Rosja wydaje rocznie na program kosmiczny?",
    ],
    "en": [
        "How can a regime survive when everyone knows it is corrupt?",
        "Who decides that a bank transfer looks suspicious?",
        "Should a doctor let AI write the visit note?",
        "Why does a chatbot make things up so confidently?",
        "Did artificial intelligence really solve the Navier–Stokes equations?",
        "Can recycled glass replace marble?",
        "How do you build an accounting system from scratch?",
        "What makes a song sound deep or bright?",
        "How much does Russia spend on its space programme each year?",
    ],
}


def main(wynik):
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer(MODEL, device="cpu")
    w = [dict(lang=j, nr=i, q=q) for j, lista in PYTANIA.items() for i, q in enumerate(lista, 1)]
    e = m.encode(["query: " + x["q"] for x in w], normalize_embeddings=True)
    for x, v in zip(w, e):
        x["v"] = [float(f"{y:.7g}") for y in v]
    json.dump(w, open(wynik, "w"), ensure_ascii=False)
    print(len(w), "pytan")


if __name__ == "__main__":
    main(sys.argv[1])
