"""Piosenki o najbliższych słowach: odczyt z lyrics_chunks, z miejscem na mapie brzmienia.

Podaje tytuł, wykonawcę i miejsce. Samych słów nie oddaje, bo endpoint jest publiczny.
"""

from app import app
from rag_teksty import z_bazy

ILE = 7
WYSPY = ("spotify:wyspa-glebi", "spotify:wyspa-swiatla", "spotify:wyspa-ruchu")

# Miejsce piosenki: wyspa, most albo peryferia z playlist. Nagranie z historycznego zbioru v08
# bez takiej playlisty leży w strefie przejściowej, a pozostałych mapa nie obejmuje.
SQL_PIOSENKI = """
WITH obszary AS (
    SELECT DISTINCT x.utwu_id, p.playlist_series_id AS seria, p.name
    FROM playlist p
    JOIN playlist_item i USING (playlist_id)
    JOIN external_track_utwu x USING (external_track_pk)
    WHERE p.playlist_series_id ~ '^spotify:(wyspa-|most-|peryferia)'
)
SELECT m.utwu_id, m.lyrics_id, m.title_original, m.artist_original,
       COALESCE((SELECT array_agg(o.seria ORDER BY o.seria DESC) FROM obszary o WHERE o.utwu_id = m.utwu_id),
                '{}') AS serie,
       COALESCE((SELECT array_agg(o.name ORDER BY o.seria DESC) FROM obszary o WHERE o.utwu_id = m.utwu_id),
                CASE WHEN EXISTS (SELECT 1 FROM audio_feature_snapshots a
                                  WHERE a.audio_id = m.audio_id AND a.dataset_version = 'v08')
                     THEN ARRAY['Strefa przejściowa'] ELSE ARRAY['Poza mapą'] END) AS miejsca
FROM middle_end m
WHERE m.lyrics_status <> 'paraphase'
  AND EXISTS (SELECT 1 FROM lyrics_chunks c WHERE c.lyrics_id = m.lyrics_id)
"""

# Długie słowa mają kilka wektorów; liczy się najbliższa para. Streszczenia (paraphase) są pominięte.
SQL_NAJBLIZSZE = f"""
SELECT c.lyrics_id, MIN(c.embedding OPERATOR(extensions.<=>) w.embedding) AS odleglosc
FROM lyrics_chunks w
JOIN lyrics_chunks c ON c.lyrics_id <> w.lyrics_id
WHERE w.lyrics_id = %s
  AND EXISTS (SELECT 1 FROM middle_end m
              WHERE m.lyrics_id = c.lyrics_id AND m.lyrics_status <> 'paraphase')
GROUP BY c.lyrics_id
ORDER BY odleglosc, c.lyrics_id LIMIT {ILE}
"""

# Do rysunku: pary bliższe niż 0,105 oraz siedem najbliższych każdej piosenki z mapy.
SQL_PARY = f"""
WITH p AS (
    SELECT lyrics_a AS a, lyrics_b AS b, distance AS d FROM lyrics_distances
    WHERE lyrics_a = ANY(%s) AND lyrics_b = ANY(%s)
), r AS (
    SELECT a, b, d, ROW_NUMBER() OVER (PARTITION BY x ORDER BY d, y) AS n
    FROM (SELECT a, b, d, a AS x, b AS y FROM p UNION ALL SELECT a, b, d, b, a FROM p) u
)
SELECT DISTINCT a, b, d FROM r WHERE d < 0.105 OR n <= {ILE} ORDER BY d, a, b
"""


def piosenka(wiersz):
    return {"title": wiersz[2], "artist": wiersz[3], "places": list(wiersz[5])}


@app.get("/api/piosenki/wyspy")
def api_piosenki_wyspy():
    def czytaj(conn):
        nazwy = dict(conn.execute(
            "SELECT playlist_series_id, name FROM playlist WHERE playlist_series_id = ANY(%s)", (list(WYSPY),)
        ).fetchall())
        wiersze = conn.execute(SQL_PIOSENKI + " ORDER BY LOWER(m.artist_original), LOWER(m.title_original), m.utwu_id").fetchall()
        return {"islands": [
            {"name": nazwy[seria], "songs": [
                {"utwu_id": w[0], "title": w[2], "artist": w[3]} for w in wiersze if seria in w[4]
            ]} for seria in WYSPY if seria in nazwy
        ]}

    return z_bazy(czytaj)


@app.get("/api/piosenki/podobne-slowa/<utwu_id>")
def api_piosenki_podobne_slowa(utwu_id):
    def czytaj(conn):
        wzor = conn.execute(SQL_PIOSENKI + " AND m.utwu_id = %s", (utwu_id,)).fetchone()
        if wzor is None:
            return None
        bliskie = conn.execute(SQL_NAJBLIZSZE, (wzor[1],)).fetchall()
        # Jedne słowa mogą należeć do kilku nagrań, a każde nagranie ma własne miejsce na mapie.
        nagrania = {}
        for w in conn.execute(
            SQL_PIOSENKI + " AND m.lyrics_id = ANY(%s) ORDER BY m.utwu_id", ([b[0] for b in bliskie],)
        ).fetchall():
            lista = nagrania.setdefault(w[1], [])
            if piosenka(w) not in lista:
                lista.append(piosenka(w))
        return {
            "source": piosenka(wzor),
            "results": [
                {"similarity": round(1 - float(odleglosc), 3), "recordings": nagrania[lyrics_id]}
                for lyrics_id, odleglosc in bliskie
            ],
        }

    return z_bazy(czytaj)


@app.get("/api/piosenki/mapa-slow")
def api_piosenki_mapa_slow():
    """Kropki i kreski: songs to [tytuł, wykonawca, miejsce, numer słów], pairs to [słowa, słowa, odległość * 1000]."""
    def czytaj(conn):
        wiersze = [w for w in conn.execute(SQL_PIOSENKI + " ORDER BY m.utwu_id").fetchall() if w[5][0] != "Poza mapą"]
        teksty = sorted({w[1] for w in wiersze})
        numer = {lyrics_id: i for i, lyrics_id in enumerate(teksty)}
        return {
            "songs": [[w[2], w[3], w[5][0], numer[w[1]]] for w in wiersze],
            "pairs": [[numer[a], numer[b], round(d * 1000)]
                      for a, b, d in conn.execute(SQL_PARY, (teksty, teksty)).fetchall()],
        }

    return z_bazy(czytaj)
