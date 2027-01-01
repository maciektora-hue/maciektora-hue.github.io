# Sutra Serca

Wersja: 01.01 · Data: 2027-01-01

Kopia strony i danych z `hue-nexus/happy-hue-ledger`, wykonana na polecenie Maćka z 2027-01-01.
Od tej chwili obie wersje żyją osobno: zmiana w jednej nie przechodzi do drugiej.

- **Strony:** `sutra-serca/` i `sutra-serca/sznurek/`. Link na stronie głównej, po polsku i po angielsku.
- **Dane:** Supabase `maciekGithubHue`, siedem tabel `sanskrit_*` oraz `tibetan_lines` i `tibetan_syllables`
  (1275 rekordów). Sumy kontrolne wszystkich tabel zgodne ze źródłem; zmieniono tylko przedrostek ścieżek obrazów.
- **API:** `GET https://piosenki-api.onrender.com/api/teksty-sanskryckie/sutra-serca`, kod w `piosenki/teksty_sanskryckie.py`.
- **Migracje:** `migrations/`, wykonane. Nie uruchamiaj ich ponownie na `maciekGithubHue`, bo tabele już istnieją.
- **Źródło tekstu tybetańskiego, transliteracji, pasków i przekładu z tybetańskiego:**
  Związek Buddyjski Bencien Karma Kamtsang, [„Sutra Serca — paski”](https://benchen.org.pl/wp-content/uploads/2025/11/Sutra-Serca-paski.pdf).
