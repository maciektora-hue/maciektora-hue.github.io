# RAG — czasy kroków i stan prac

Wersja: 01.00 · Data: 2026-12-27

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
| Porównanie wariantów na 10 pytaniach | — | — | — | nie ruszyło, wyników nie ma |

Czas obejmuje pracę poleceń, bez pisania skryptów i odpowiedzi. Plik małego modelu (471 MB)
był na dysku o 11:11:10; czasu wczytania i samego liczenia A nie zmierzono osobno.

## Stan

- Pytania z `PYTANIA_TESTOWE.md`: zatwierdzone przez Maćka o 11:08:45.
- Model: `intfloat/multilingual-e5-small`, wybrany przez Maćka o 11:10:08. Duży model i reranker
  nie są pobrane.
- Skrypty `chunki.py` i `test_rag.py`: napisane, tylko w kontenerze. `test_rag.py` nie przeszedł
  jeszcze ani razu do końca.
- Baza SQL i strona WWW: bez zmian.
