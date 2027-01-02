# RAG — czasy kroków i stan prac

Wersja: 01.19 · Data: 2027-01-02

Kroki w tabeli z 2026-12-27. Godziny w UTC; w Polsce o godzinę później. Źródło: zapis sesji
i znaczniki czasu plików w kontenerze.

## Czasy

| Krok | Start | Koniec | Trwał | Wynik |
|---|---|---|---|---|
| Pierwsze cięcie tekstów, z poprawkami (limit 500 tokenów) | 10:55:29 | 10:56:16 | 47 s | zrobione: 823 chunki A, 1077 chunków B |
| Zapis i sprawdzenie pytań testowych | 11:07:49 | 11:07:50 | poniżej 1 s | zrobione |
| Wypchnięcie pytań na GitHuba | 11:07:52 | 11:07:54 | 2 s | zrobione |
| Instalacja bibliotek | 11:08:52 | 11:09:17 | 25 s | zrobione |
| Pobranie trzech modeli naraz | 11:09:23 | 11:09:25 | 2 s | **nieudane**: brak programu `hf`, nic się nie pobrało |
| Pobranie tagów i streszczeń z API | 11:09:25 | 11:09:27 | 2 s | zrobione |
| Ponowne cięcie pod mały model (limit 450 tokenów) | 11:10:54 | 11:11:03 | 9 s | zrobione: 917 chunków A, 1186 chunków B |
| Pobranie i wczytanie małego modelu, embeddingi A | 11:11:03 | 11:12:10 | 67 s | zrobione: 917 wektorów po 384 liczby |
| Embeddingi B | 11:12:10 | 11:12:31 | 21 s do przerwania | **przerwane** przez Maćka, nic nie zapisano |
| Powtórka testu w całości, mały model bez rerankera | 11:14:09 | 11:16:09 | 2 min | zrobione, wyniki niżej |
| — w tym embeddingi A | — | 11:15:09 | 55 s | 917 wektorów |
| — w tym embeddingi B | — | 11:16:08 | 59 s | 1186 wektorów |
| Pobranie rerankera (2,27 GB) | 11:28:20 | 11:28:29 | 9 s | zrobione |
| Test z rerankerem, na gotowych wektorach | 11:29:02 | 11:30:34 | 92 s | zrobione |
| — w tym reranker: tagi / A / B | — | — | 7 s / 32 s / 28 s | 174 / 200 / 200 par pytanie–tekst |

Czas obejmuje pracę poleceń, bez pisania skryptów i odpowiedzi. Plik małego modelu (471 MB)
był na dysku o 11:11:10; czasu wczytania i samego liczenia A nie zmierzono osobno.

## Wyniki: mały model, bez rerankera

Trafienie to dosłowny cytat w pierwszych pięciu wynikach; dziewięć pytań z odpowiedzią.

| Wariant | Trafienia | Pierwsza piątka, średnio |
|---|---|---|
| 0. Tagi | 3/9 | 3634 tokeny |
| A. Stałe chunki | 5/9 | 2227 tokenów |
| B. Chunki po sekcjach | 7/9 | 1582 tokeny |

Pozycja cytatu na liście („—” = brak w pierwszych 200):

| Pytanie | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| 0. Tagi | — | 23 | 14 | 49 | 5 | 1 | — | 1 | — |
| A | 15 | 6 | 3 | 1 | 3 | 1 | 10 | 2 | — |
| B | 4 | 2 | 4 | 1 | 4 | 1 | 11 | 2 | — |

- **Pytanie 9 jest źle ułożone.** Odpowiedź jest też po polsku, w `gradually-suddenly`
  (`#antifragile-dark-legitimacy`) i w `kolumbryna` (`#disinfolklore-dark-legitimacy`). A miał ją na
  miejscu 1, B na miejscu 3. Punktacji po fakcie nie zmieniono. Angielski cytat był daleko: miejsce
  667 w A i 880 w B, więc wyszukiwanie między językami tu zawiodło.
- **Pytanie 7:** oba warianty chunków trafiły w dobrą sekcję, ale nie w fragment z cytatem.
- **Pytanie 10:** najwyższe podobieństwo było najniższe ze wszystkich pytań (A 0,840, B 0,842), ale
  następne pytanie miało 0,847 i 0,852. To za mała różnica, żeby pewnie rozpoznać brak odpowiedzi.
- **Wariant 0** to automatyczne dopasowanie słów z tagów, tytułów i streszczeń (BM25), a nie
  Claude, który sam dobiera tagi w rozmowie.
- Przewaga B nad A to dwa pytania z dziewięciu: wskazówka, nie dowód.

## Wyniki: mały model z rerankerem

Reranker `BAAI/bge-reranker-v2-m3` układa od nowa pierwsze 20 wyników każdego wariantu.

| Wariant | Trafienia w piątce | Cytat na 1. miejscu | Bez rerankera na 1. miejscu |
|---|---|---|---|
| 0. Tagi | 4/9 | 2/9 | 2/9 |
| A. Stałe chunki | 7/9 | 5/9 | 2/9 |
| B. Chunki po sekcjach | 7/9 | **7/9** | 2/9 |

| Pytanie | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| 0. Tagi | — | — | 2 | — | 2 | 1 | — | 1 | — |
| A | 1 | 1 | 2 | 1 | 1 | 3 | 15 | 1 | — |
| B | 1 | 1 | 1 | 1 | 1 | 1 | 8 | 1 | — |

Tu „—” oznacza brak w dwudziestce, którą dostał reranker.

- **Pytanie 10:** najwyższa ocena rerankera to 0,002 w A i w B; następne pytanie miało 0,097 w A
  i 0,142 w B. To jedno pytanie bez odpowiedzi;
  drugi test (niżej) pokazał, że na próg „nie wiem” ocena rerankera nie wystarcza.
- **Pytanie 7:** nadal pudło (B: z 11. na 8. miejsce, A: z 10. na 15.).
- **Pytanie 9:** liczone jako pudło, choć na 1. miejscu w A i B jest polski fragment z odpowiedzią.
- Koszt rerankera to ok. 3 sekundy na pytanie na procesorze kontenera (4 rdzenie).

Pierwsza piątka na każde pytanie: `WYNIKI_PYTAN.md`. Wektory pytań: `wektory_pytan.json`.

## Wyniki: teksty spoza Rosji — 2027-01-01

Pytania: `PYTANIA_TESTOWE_TEKSTY.md`, zapisane przed pomiarem; ułożył je Claude, Maciek ich nie zatwierdzał. Skrypt:
`test_rag_teksty.py`. Zbiór: 1020 chunków po sekcjach (691 polskich, 329 angielskich). Trafienie jak wyżej,
po 9 pytań z odpowiedzią w każdym języku.

| Wariant | Piątka, polskie | Piątka, angielskie | Piątka razem | 1. miejsce razem |
|---|---|---|---|---|
| Tagi | 3/9 | 4/9 | 7/18 | 2/18 |
| Tagi z rerankerem | 3/9 | 8/9 | 11/18 | 6/18 |
| Wektory | 5/9 | 5/9 | 10/18 | 5/18 |
| Wektory z rerankerem | 5/9 | 9/9 | **14/18** | 8/18 |

- **Pudła wektorów z rerankerem:** pytania 3, 7, 8 i 9. Cytat był za daleko, żeby trafić do dwudziestki dla rerankera.
- **Ocena rerankera nie wystarcza na próg „nie wiem”.** Pytanie 20, bez odpowiedzi, dostało 0,228, więcej niż 14 z 18 pytań
  z odpowiedzią; drugie bez odpowiedzi, 10, dostało 0,004. Wcześniejszy wniosek z testu o Rosji się nie potwierdził.
- Trafienie w sekcję z tagów jest łatwiejsze niż w chunk, bo liczy się cała sekcja. Wektory wygrały mimo to.
- Tabela na stronie RAG podaje trafienia w pierwszej piątce.

## Stan

- Pytania z `PYTANIA_TESTOWE.md`: zatwierdzone przez Maćka o 11:08:45.
- Model: `intfloat/multilingual-e5-small`, wybrany przez Maćka o 11:10:08. Duży model
  nie jest pobrany, reranker jest.
- Skrypty `chunki.py` i `test_rag.py`: napisane, w tym katalogu. `test_rag.py` przeszedł
  w całości bez rerankera i z nim.
- Baza SQL `maciekGithubHue`: chunki wariantów A i B z wektorami są w tabeli `content_chunks`, opis niżej.
- Strona WWW: bez zmian, niczego z tej tabeli nie czyta.

## Wektory w SQL

Tabela `content_chunks`: 3716 chunków ze 118 plików, 16 MB. Migracje `create_content_chunks_with_vectors`,
`content_chunks_add_variant` i `content_chunks_add_lang_and_source_file`, rozszerzenie `vector` 0.8.2.

| `chunk_variant` | Wariant | Chunki |
|---|---|---|
| `sections` | B, po sekcjach (lepszy w teście) | 2799: Rosja 1186, pozostałe teksty 1613 |
| `fixed` | A, stała długość, tylko Rosja | 917 |

W wierszu: numer w wariancie (`chunk_no`, jak „nr” w `WYNIKI_PYTAN.md`), dokument, sekcja, w której
chunk się zaczyna, wszystkie objęte sekcje (`section_ids`), ścieżka nagłówków, tekst, liczba tokenów,
nazwa modelu, wektor `vector(384)`, język treści (`lang`) i plik w repozytorium (`source_file`). W wariancie A 465 chunków obejmuje więcej niż jedną sekcję.

**Zawsze filtruj po `chunk_variant`.** Bez tego ten sam fragment wróci dwa razy, raz z każdego cięcia.

- **Sprawdzone:** suma kontrolna importu, liczba wierszy, zgodność sekcji z dokumentem. Pierwsza
  piątka dla wszystkich 10 pytań policzona w SQL jest w obu wariantach identyczna z `WYNIKI_PYTAN.md`.
- **Dostęp:** RLS włączone, bez polityk; role `anon` i `authenticated` nie mają uprawnień.
- **Indeks wektorowy:** brak; przy 3716 wierszach baza porównuje wszystkie.
- **Zapytanie:** pytanie trzeba najpierw zamienić na wektor tym samym modelem, z przedrostkiem
  `query: `. Baza tego nie robi. Potem:

```sql
select chunk_id, heading_path, 1 - (embedding <=> '[...]'::vector) as podobienstwo
from content_chunks where chunk_variant = 'sections'
order by embedding <=> '[...]'::vector limit 20;
```

- **Tekst i wektory są pochodną plików HTML.** Po zmianie tekstu trzeba je policzyć i wgrać od nowa.

## Pozostałe teksty — 2027-01-01

Wektor ma każdy kawałek każdego aktualnego tekstu strony, także gdy jeden tekst jest tłumaczeniem
drugiego. Ten sam model i to samo cięcie po sekcjach, skrypt `chunki_tekstow.py`, 1554 chunki:

- **AuDHD, teksty ogólne i opisy analiz piosenek:** 39 dokumentów ze spisu w SQL, 818 chunków.
- **Angielskie wersje:** 12 tekstów, 236 chunków. Mają ten sam `document_id` i `section_id` co polskie,
  różni je `lang` i `source_file`. Adres angielskiej strony to adres polskiej plus `index-en.html`.
- **Strony spoza spisu:** Półka wstydu z notatkami `.md`, strona główna, strony działów, CV, inżynieria,
  techniczne i mapy tematów o Rosji, 434 chunki. `document_id` i `section_id` są puste, wskazuje je
  `source_file`.
- **Sutra Serca:** 66 chunków z bazy, każda wersja osobno: sanskryt i tybetański, polski zapis wymowy
  obu i dwa polskie przekłady. Strony w podkatalogach `sutra-serca/` mają tę samą treść.

Język (`lang`: `pl`, `en`, `sa`, `bo`) opisuje treść kawałka, a nie plik. Polskie teksty mają angielskie
bibliografie, więc 46 kawałków z polskich stron ma `en`. Jakość wektorów tybetańskich i sanskryckich
nie była sprawdzana.

**Bez wektorów:**

- stare wersje i przekierowania (w tym dokumenty 17, 19 i 20), archiwum i `osierocone-html/`,
- kopie tekstów o Rosji bez kotwic, bo ta sama treść jest w plikach `-anchory`,
- spisy treści; ich nagłówki są i tak w ścieżce każdego kawałka,
- szablony, przeglądarki danych i wykresy bez tekstu do czytania,
- dokumentacja techniczna repozytorium (`.md` poza `bledy-AI/`).

**Tłumaczenia nie mają takich samych wektorów.** Na 187 parach sekcji średnie podobieństwo to 0,884,
a różnych sekcji 0,775; żadna para nie jest identyczna. W całym zbiorze tłumaczenie jest najbliższe
polskiemu oryginałowi w 10 parach na 187, a po ograniczeniu do `lang = 'en'` w 142. Dlatego pytaj
osobno w każdym języku:

```sql
select source_file, heading_path, 1 - (embedding <=> '[...]'::vector) as podobienstwo
from content_chunks where chunk_variant = 'sections' and lang = 'pl'
order by embedding <=> '[...]'::vector limit 20;
```

- **Sprawdzone:** sumy kontrolne importu i zgodność wszystkich tekstów w bazie z kontenerem.
- **Test trafności:** [wyniki dla tekstów spoza Rosji](#wyniki-teksty-spoza-rosji--2027-01-01). `PYTANIA_TESTOWE.md` dotyczy tylko Rosji; dawną
  pierwszą piątkę daje ograniczenie do `chunk_no <= 1186`.
- **Po zmianie tekstu:** uruchom skrypt, porównaj chunki według `source_file` i podmień wiersze zmienionych
  plików. `chunk_no` nie musi być ciągły.

## Przykłady pytań i podobne fragmenty — 2027-01-01

Podstrona [`rag/pytania/`](https://maciektora-hue.github.io/rag/pytania/) ma po 9 przykładów pytań w każdym języku.
Kliknięcie pokazuje odpowiedź i 5 fragmentów, a „Podobne fragmenty” szuka od wybranego kawałka dalej.

- **Bez modelu na serwerze i bez kosztów:** wektory pytań leżą w tabeli `rag_demo_questions`, a porównuje je baza.
  Zapytanie trwa średnio 10 ms. Skrypt pytań: [`pytania_strony.py`](pytania_strony.py).
- **API:** [`piosenki/rag_teksty.py`](../../piosenki/rag_teksty.py), trzy adresy tylko do odczytu.
- **Język:** wyniki są w języku pytania albo fragmentu, na podstawie kolumny `lang`.
- **Podobne:** najwyżej jeden fragment z każdego innego tekstu.
- **Pominięte:** strona `rag/`, bo cytuje te pytania, oraz strona główna i spisy `audhd/` i `rosja/`,
  bo ich zapowiedzi wygrywały z samymi tekstami.
- **To pokaz, nie test.** Pytania ułożył Claude. Ostatnie w każdym języku nie ma odpowiedzi w tekstach,
  a wektory i tak coś zwracają. Podobieństwo ma sens tylko do układania kolejności: niepowiązane
  fragmenty też mają zwykle ponad 0,8.
- **Reranker, 2027-01-01:** `BAAI/bge-reranker-v2-m3` ułożył od nowa po 20 pierwszych wyników 18 pytań: 360 par
  w 39 s na procesorze kontenera. Nowy fragment na 1. miejscu w 12 pytaniach. Najwyższa ocena: 0,002 przy obu
  pytaniach bez odpowiedzi, od 0,019 do 0,999 przy pozostałych. Oceny leżą w tabeli `rag_demo_reranked`,
  a strona pozwala przełączyć kolejność. Po zmianie pytań albo tekstów policz je od nowa:
  [`reranker_pytan.py`](reranker_pytan.py). Trafności nikt nie oceniał.
- **Odpowiedzi, 2027-01-01:** napisał je Claude w sesji Claude Code, tylko z 5 fragmentów najwyżej ocenionych przez
  reranker. Leżą w tabeli `rag_demo_answers`; `[n]` w tekście to n-ty numer z `chunk_ids`. Sprawdzono, że każda
  liczba z odpowiedzi jest w tych fragmentach. Niezależnej oceny nie było.
- **Po zmianie tekstów:** podmiana chunków kasuje ich oceny w `rag_demo_reranked`. Gdy pierwsza piątka przestaje zgadzać się
  z `chunk_ids`, API nie podaje odpowiedzi. Policz wtedy reranker i napisz odpowiedź od nowa.
- **Kotwice:** angielskie strony mają te same kotwice co polskie. Tam, gdzie wcześniej były inne, stare zostały obok,
  w pustym `<span id>` w nagłówku, bo mogą prowadzić do nich rozesłane linki.
