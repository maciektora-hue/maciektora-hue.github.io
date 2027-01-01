-- Odległości między słowami wszystkich piosenek: każda para tekstów raz, lyrics_a < lyrics_b.
-- Odległość = 1 - podobieństwo cosinusowe; przy długich słowach liczy się najbliższa para kawałków.
-- Streszczenia (lyrics_status = 'paraphase') są pominięte.
CREATE TABLE IF NOT EXISTS lyrics_distances (
    lyrics_a text NOT NULL REFERENCES lyrics (lyrics_id) ON UPDATE CASCADE ON DELETE CASCADE,
    lyrics_b text NOT NULL REFERENCES lyrics (lyrics_id) ON UPDATE CASCADE ON DELETE CASCADE,
    distance real NOT NULL,
    PRIMARY KEY (lyrics_a, lyrics_b),
    CHECK (lyrics_a < lyrics_b)
);
CREATE INDEX IF NOT EXISTS lyrics_distances_b_idx ON lyrics_distances (lyrics_b);
ALTER TABLE lyrics_distances ENABLE ROW LEVEL SECURITY;
REVOKE ALL ON lyrics_distances FROM anon, authenticated;

-- Po dodaniu piosenki albo zmianie jej wektora uruchom ten INSERT jeszcze raz.
WITH teksty AS MATERIALIZED (
    SELECT DISTINCT lyrics_id FROM middle_end
    WHERE lyrics_id IS NOT NULL AND lyrics_status <> 'paraphase'
)
INSERT INTO lyrics_distances (lyrics_a, lyrics_b, distance)
SELECT a.lyrics_id, b.lyrics_id, MIN(a.embedding OPERATOR(extensions.<=>) b.embedding)
FROM lyrics_chunks a
JOIN lyrics_chunks b ON a.lyrics_id < b.lyrics_id
WHERE a.lyrics_id IN (SELECT lyrics_id FROM teksty)
  AND b.lyrics_id IN (SELECT lyrics_id FROM teksty)
GROUP BY a.lyrics_id, b.lyrics_id
ON CONFLICT (lyrics_a, lyrics_b) DO UPDATE SET distance = EXCLUDED.distance;
