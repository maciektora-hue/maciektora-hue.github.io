# Jak dzielić piosenki dłuższe niż chunk

Wersja: 01.00 · Data: 2026-12-27

Decyzja: długie teksty dzielimy na możliwie równe części, na granicy zwrotek.
Skrypt: [`chunki_piosenek.py`](chunki_piosenek.py). Model ten sam co przy prozie:
`intfloat/multilingual-e5-small`, limit 450 tokenów na chunk.

## Ile tego jest

Policzone tokenizerem modelu na wszystkich 939 tekstach z tabeli `lyrics`.

| | Tekstów |
|---|---|
| Mieszczą się w całości (do 450 tokenów) | 822 |
| Za długie | 117 |
| — z podziałem na zwrotki | 101 |
| — jeden blok bez zwrotek | 16 |

Mediana wszystkich tekstów to 283 tokeny, mediana za długich 520, najdłuższy ma 1179.

## Porównane sposoby

| Sposób | Wynik | Ocena |
|---|---|---|
| Do pełna, reszta do następnej części | w 47 ze 101 tekstów ostatnia część ma poniżej 100 tokenów, najkrótsza 7 | odrzucone: wektor z resztek |
| **Równe części, między zwrotkami** | 115 tekstów na 2 części, 2 na 3; najmniejsza część ma 155 tokenów | **wybrane** |
| Usunięcie powtórzonych zwrotek i refrenów | 45 ze 117 mieści się wtedy w całości | odrzucone: powtórzenie też coś znaczy |
| Ucięcie po limicie | znika koniec tekstu | odrzucone: puenta bywa na końcu |

## Reguły

1. Tekst do 450 tokenów to jeden chunk.
2. Dłuższy dostaje najmniejszą możliwą liczbę części. Cięcie wypada tam, gdzie najdłuższa część jest
   najkrótsza.
3. Tniemy między zwrotkami. W 16 tekstach bez zwrotek tniemy między wersami, nigdy w środku wersu.
4. Bez zakładki: cięcie wypada w naturalnej przerwie.
5. Tytuł utworu poprzedza tekst każdej części przy liczeniu wektora.
6. Wynik liczymy na tekst, nie na część: liczy się najlepsza część, więc długa piosenka nie zajmuje
   dwóch miejsc na liście.

Razem: **1058 chunków** z 939 tekstów. Skrypt sprawdza, że żaden znak tekstu nie ginie.

Słów piosenek nie zapisujemy w repozytorium, bo jest publiczne. Chunk to numer tekstu i pozycje
znaków; sam tekst zostaje w SQL.
