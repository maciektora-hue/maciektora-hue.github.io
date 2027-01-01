# RAG — czasy kroków i stan prac

Wersja: 01.06 · Data: 2027-01-01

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
  i 0,142 w B. Ocena rerankera nadaje się więc na próg „nie wiem”, ale to jedno pytanie bez odpowiedzi.
- **Pytanie 7:** nadal pudło (B: z 11. na 8. miejsce, A: z 10. na 15.).
- **Pytanie 9:** liczone jako pudło, choć na 1. miejscu w A i B jest polski fragment z odpowiedzią.
- Koszt rerankera to ok. 3 sekundy na pytanie na procesorze kontenera (4 rdzenie).

Pierwsza piątka na każde pytanie: `WYNIKI_PYTAN.md`. Wektory pytań: `wektory_pytan.json`.

## Stan

- Pytania z `PYTANIA_TESTOWE.md`: zatwierdzone przez Maćka o 11:08:45.
- Model: `intfloat/multilingual-e5-small`, wybrany przez Maćka o 11:10:08. Duży model
  nie jest pobrany, reranker jest.
- Skrypty `chunki.py` i `test_rag.py`: napisane, w tym katalogu. `test_rag.py` przeszedł
  w całości bez rerankera i z nim.
- Baza SQL `maciekGithubHue`: chunki wariantów A i B z wektorami są w tabeli `content_chunks`, opis niżej.
- Strona WWW: bez zmian, niczego z tej tabeli nie czyta.

## Wektory w SQL

Tabela `content_chunks`: 2921 chunków z 55 dokumentów. Migracje
`create_content_chunks_with_vectors` i `content_chunks_add_variant`, rozszerzenie `vector` 0.8.2.

| `chunk_variant` | Wariant | Chunki |
|---|---|---|
| `sections` | B, po sekcjach (lepszy w teście) | 2004: Rosja 1186, AuDHD 432, teksty 247, piosenki (opisy) 139 |
| `fixed` | A, stała długość, tylko Rosja | 917 |

W wierszu: numer w wariancie (`chunk_no`, jak „nr” w `WYNIKI_PYTAN.md`), dokument, sekcja, w której
chunk się zaczyna, wszystkie objęte sekcje (`section_ids`), ścieżka nagłówków, tekst, liczba tokenów,
nazwa modelu i wektor `vector(384)`. W wariancie A 465 chunków obejmuje więcej niż jedną sekcję.

**Zawsze filtruj po `chunk_variant`.** Bez tego ten sam fragment wróci dwa razy, raz z każdego cięcia.

- **Sprawdzone:** suma kontrolna importu, liczba wierszy, zgodność sekcji z dokumentem. Pierwsza
  piątka dla wszystkich 10 pytań policzona w SQL jest w obu wariantach identyczna z `WYNIKI_PYTAN.md`.
- **Dostęp:** RLS włączone, bez polityk; role `anon` i `authenticated` nie mają uprawnień.
- **Indeks wektorowy:** brak; przy 2921 wierszach baza porównuje wszystkie.
- **Zapytanie:** pytanie trzeba najpierw zamienić na wektor tym samym modelem, z przedrostkiem
  `query: `. Baza tego nie robi. Potem:

```sql
select chunk_id, heading_path, 1 - (embedding <=> '[...]'::vector) as podobienstwo
from content_chunks where chunk_variant = 'sections'
order by embedding <=> '[...]'::vector limit 20;
```

- **Tekst i wektory są pochodną plików HTML.** Po zmianie tekstu trzeba je policzyć i wgrać od nowa.

## Teksty spoza Rosji — 2027-01-01

39 dokumentów z kolekcji `audhd`, `teksty` i `piosenki`, 818 chunków, `chunk_no` od 1187 do 2004.
Ten sam model i to samo cięcie po sekcjach, skrypt `chunki_tekstow.py`. Liczenie z cięciem trwało
65 sekund.

- **Bez wektorów:** dokumenty 17, 19 i 20, czyli stare wersje. Ich pliki są już tylko
  przekierowaniami, a skrypt pomija takie dokumenty sam. Spisy treści też są pominięte.
- **Sprawdzone:** suma kontrolna importu, zgodność wszystkich tekstów z kontenerem i najbliższy sąsiad
  każdego chunka w innym dokumencie, liczony w SQL i w kontenerze.
- **Test trafności:** na nowych tekstach nie było. Stare pytania o Rosję na całym zbiorze dają nadal
  7 z 9, choć w pytaniach 2, 6 i 7 do pierwszej piątki weszły nowe teksty. W pytaniu 2 to strona
  `rag/`, która samo to pytanie cytuje. Dawną piątkę daje ograniczenie do `chunk_no <= 1186`.
- **Język:** teksty angielskie (dokumenty 36, 37 i 45) trudno znaleźć po polsku. Pytaj w obu językach.
