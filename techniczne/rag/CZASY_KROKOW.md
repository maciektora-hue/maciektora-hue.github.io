# RAG — czasy kroków i stan prac

Wersja: 01.02 · Data: 2026-12-27

Wszystkie kroki z 2026-12-27. Godziny w UTC; w Polsce o godzinę później. Źródło: zapis sesji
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

## Stan

- Pytania z `PYTANIA_TESTOWE.md`: zatwierdzone przez Maćka o 11:08:45.
- Model: `intfloat/multilingual-e5-small`, wybrany przez Maćka o 11:10:08. Duży model i reranker
  nie są pobrane.
- Skrypty `chunki.py` i `test_rag.py`: napisane, w tym katalogu. `test_rag.py` przeszedł
  w całości bez rerankera; opcja `--reranker` nie była uruchamiana.
- Baza SQL i strona WWW: bez zmian.
