"""Gotowe pytania i podobne fragmenty tekstów strony: odczyt z content_chunks i rag_demo_questions.

Wektory leżą w bazie i baza je porównuje, więc serwer nie potrzebuje modelu ani klucza do API.
"""

from flask import jsonify, request

from app import app, get_connection

WWW = "https://maciektora-hue.github.io/"
GITHUB = "https://github.com/maciektora-hue/maciektora-hue.github.io/blob/main/"
ILE = 5
ZNAKI = 420

KOLUMNY = """
    c.chunk_id, c.heading_path, c.chunk_text, c.source_file, d.canonical_url, s.anchor,
    (c.source_file ~* '-en\\.html$' AND EXISTS (
        SELECT 1 FROM content_chunks p
        WHERE p.document_id = c.document_id AND p.source_file <> c.source_file
          AND p.chunk_variant = 'sections')) AS angielska
"""
ZLACZENIA = """
    LEFT JOIN content_documents d ON d.document_id = c.document_id
    LEFT JOIN content_sections s ON s.section_id = c.section_id
"""

# Pominięte: strona rag/, bo cytuje te pytania i trafiałaby sama na siebie, oraz strony wejściowe,
# bo ich zapowiedzi tekstów wygrywałyby z samymi tekstami.
POZA = r"c.source_file !~ '^(rag/|(audhd/|rosja/)?index(-en)?\.html$)'"

SQL_PYTANIE = f"""
WITH najlepsze AS (
    SELECT DISTINCT ON (c.source_file, c.heading_path)
           c.chunk_id, c.embedding OPERATOR(extensions.<=>) q.embedding AS odleglosc
    FROM rag_demo_questions q
    JOIN content_chunks c ON c.lang = q.lang AND c.chunk_variant = 'sections'
    WHERE q.question_id = %s AND {POZA}
    ORDER BY c.source_file, c.heading_path, odleglosc
)
SELECT {KOLUMNY}, n.odleglosc
FROM najlepsze n JOIN content_chunks c USING (chunk_id) {ZLACZENIA}
ORDER BY n.odleglosc, c.chunk_id LIMIT {ILE}
"""

# Te same fragmenty ułożone wcześniej przez reranker: techniczne/rag/reranker_pytan.py.
SQL_RERANKER = f"""
SELECT {KOLUMNY}, NULL, r.vector_rank, r.score
FROM rag_demo_reranked r JOIN content_chunks c USING (chunk_id) {ZLACZENIA}
WHERE r.question_id = %s
ORDER BY r.score DESC, r.vector_rank LIMIT {ILE}
"""

# Odpowiedź napisana z góry; [n] w tekście to n-ty fragment z SQL_RERANKER.
SQL_ODPOWIEDZ = "SELECT answer, chunk_ids FROM rag_demo_answers WHERE question_id = %s"

# Najwyżej jeden fragment z każdego innego tekstu w tym samym języku.
SQL_PODOBNE = f"""
WITH najlepsze AS (
    SELECT DISTINCT ON (c.source_file)
           c.chunk_id, c.embedding OPERATOR(extensions.<=>) w.embedding AS odleglosc
    FROM content_chunks w
    JOIN content_chunks c ON c.lang = w.lang AND c.chunk_variant = 'sections'
     AND c.source_file <> w.source_file
     AND c.document_id IS DISTINCT FROM COALESCE(w.document_id, -1)
    WHERE w.chunk_id = %s AND {POZA}
    ORDER BY c.source_file, odleglosc
)
SELECT {KOLUMNY}, n.odleglosc
FROM najlepsze n JOIN content_chunks c USING (chunk_id) {ZLACZENIA}
ORDER BY n.odleglosc, c.chunk_id LIMIT {ILE}
"""

SQL_WZOR = f"""
SELECT {KOLUMNY}, NULL
FROM content_chunks c {ZLACZENIA}
WHERE c.chunk_id = %s AND c.chunk_variant = 'sections'
"""


def adres(plik, canonical, kotwica, angielska):
    if canonical:
        url = canonical + ("index-en.html" if angielska else "")
        return url + (f"#{kotwica}" if kotwica else "")
    if plik.endswith(".md"):
        return GITHUB + plik
    return WWW + (plik[: -len("index.html")] if plik.endswith("/index.html") or plik == "index.html" else plik)


def skroc(tekst):
    tekst = " ".join(tekst.split())
    return tekst if len(tekst) <= ZNAKI else tekst[:ZNAKI].rsplit(" ", 1)[0] + "…"


def fragment(wiersz):
    chunk_id, sciezka, tekst, plik, canonical, kotwica, angielska, odleglosc = wiersz
    wynik = {
        "chunk_id": chunk_id,
        "heading_path": sciezka.split(" > "),
        "excerpt": skroc(tekst),
        "url": adres(plik, canonical, kotwica, angielska),
    }
    if odleglosc is not None:
        wynik["similarity"] = round(1 - float(odleglosc), 3)
    return wynik


def z_bazy(funkcja):
    conn = None
    try:
        conn = get_connection()
        dane = funkcja(conn)
        return (jsonify(dane), 200) if dane is not None else (jsonify(status="not_found"), 404)
    except Exception:
        app.logger.exception("Nie udało się odczytać wektorów tekstów")
        return jsonify(status="error"), 500
    finally:
        if conn is not None:
            conn.close()


@app.get("/api/rag/pytania")
def api_rag_pytania():
    lang = "en" if request.args.get("lang") == "en" else "pl"

    def czytaj(conn):
        wiersze = conn.execute(
            "SELECT question_id, question FROM rag_demo_questions WHERE lang = %s ORDER BY sort_order",
            (lang,),
        ).fetchall()
        return {"lang": lang, "questions": [{"question_id": i, "question": q} for i, q in wiersze]}

    return z_bazy(czytaj)


@app.get("/api/rag/pytania/<int:question_id>")
def api_rag_pytanie(question_id):
    def czytaj(conn):
        q = conn.execute(
            "SELECT question, has_answer FROM rag_demo_questions WHERE question_id = %s", (question_id,)
        ).fetchone()
        if q is None:
            return None
        wyniki = conn.execute(SQL_PYTANIE, (question_id,)).fetchall()
        reranker = [
            {**fragment(w[:8]), "vector_rank": w[8], "score": round(float(w[9]), 3)}
            for w in conn.execute(SQL_RERANKER, (question_id,)).fetchall()
        ]
        odp = conn.execute(SQL_ODPOWIEDZ, (question_id,)).fetchone()
        # Po przeliczeniu rerankera numery źródeł mogłyby wskazywać inne fragmenty, więc stara odpowiedź znika.
        aktualna = odp and list(odp[1]) == [f["chunk_id"] for f in reranker]
        return {
            "question": q[0],
            "has_answer": q[1],
            "answer": odp[0] if aktualna else None,
            "results": [fragment(w) for w in wyniki],
            "reranked": reranker,
        }

    return z_bazy(czytaj)


@app.get("/api/rag/podobne/<int:chunk_id>")
def api_rag_podobne(chunk_id):
    def czytaj(conn):
        wzor = conn.execute(SQL_WZOR, (chunk_id,)).fetchone()
        if wzor is None:
            return None
        wyniki = conn.execute(SQL_PODOBNE, (chunk_id,)).fetchall()
        return {"source": fragment(wzor), "results": [fragment(w) for w in wyniki]}

    return z_bazy(czytaj)
