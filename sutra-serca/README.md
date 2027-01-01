# Sutra Serca

Wersja: 01.04 · Data: 2027-01-01

Kopia strony i danych z `hue-nexus/happy-hue-ledger`, wykonana na polecenie Maćka z 2027-01-01.
Od tej chwili obie wersje żyją osobno: zmiana w jednej nie przechodzi do drugiej.

- **Strony:** `sutra-serca/` i `sutra-serca/sznurek/`. Link na stronie głównej, po polsku i po angielsku.
- **Proste strony statyczne**, po jednej na wersję tekstu, z podziałem na te same zwrotki:
  `sanskryt/`, `transliteracja-z-sanskrytu/`, `tybetanski/`, `transliteracja-z-tybetanskiego/`,
  `tlumaczenie-blizsze-sanskrytowi/`, `tlumaczenie-benchen/`. Prowadzą do nich linki na stronie `sutra-serca/`. Tekst jest wpisany w HTML według SQL
  ze stanu 2027-01-01; po zmianie w SQL popraw też stronę.
- **Grafika sznurka** (`sznurek/index.html`), rysowana w SVG i CSS:
  - Krajobraz z górami, stupą, klasztorem i czterema jakami stoi w miejscu, a lina z flagami przewija się nad nim.
  - Funkcja `layout()` liczy linę i punkty zawieszenia flag z jednego wzoru. Zmieniaj je razem, bo inaczej flagi odczepią się od liny.
  - Między słupami wisi najwyżej siedem flag (`FLAGS_PER_SPAN`). Kolory flag są w tablicy `palette`.
  - Szeroka sylaba zmniejsza się do szerokości złotej ramki.
  - Flagi, gwiazdy i jaki się ruszają; systemowe ograniczenie animacji to wyłącza.
- **Dane:** Supabase `maciekGithubHue`, siedem tabel `sanskrit_*` oraz `tibetan_lines` i `tibetan_syllables`
  (1275 rekordów). Sumy kontrolne wszystkich tabel zgodne ze źródłem; zmieniono tylko przedrostek ścieżek obrazów.
- **API:** `GET https://piosenki-api.onrender.com/api/teksty-sanskryckie/sutra-serca`, kod w `piosenki/teksty_sanskryckie.py`.
- **Migracje:** `migrations/`, wykonane. Nie uruchamiaj ich ponownie na `maciekGithubHue`, bo tabele już istnieją.
- **Źródło tekstu tybetańskiego, transliteracji, pasków i przekładu z tybetańskiego:**
  Związek Buddyjski Bencien Karma Kamtsang, [„Sutra Serca — paski”](https://benchen.org.pl/wp-content/uploads/2025/11/Sutra-Serca-paski.pdf).
