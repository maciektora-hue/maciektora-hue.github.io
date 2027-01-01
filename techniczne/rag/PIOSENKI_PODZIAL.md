# Jak dzielić piosenki dłuższe niż chunk

Wersja: 01.03 · Data: 2027-01-01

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

## Wektory w SQL

Tabela `lyrics_chunks` w `maciekGithubHue`: 1058 wektorów po 384 liczby, wszystkie 939 tekstów, 2,2 MB.
Policzone 2026-12-27 w 57 sekund na procesorze kontenera skryptem
[`wektory_piosenek.py`](wektory_piosenek.py). Migracja `create_lyrics_chunks_with_vectors`.

- **Tekst części** to `substr(lyrics.lyrics_text, char_start, char_length)`; słów nie powielamy.
- **Nieaktualny wektor:** `source_md5` inny niż `md5(lyrics.lyrics_text)`. Trzeba go policzyć od nowa.
- **Tytuł** w `title_prefix`. Sześć tekstów nie ma przypisanego utworu, więc nie ma też tytułu.
- **Język** w `lang`, od 2027-01-01, migracja `lyrics_chunks_add_lang`. To kod ISO 639 (`pl`, `en`, `fr`…)
  albo `podlaski` („Lusterka”). Opisuje treść kawałka: piosenka w dwóch językach ma ten, którego jest więcej,
  a polskie streszczenie obcej piosenki ma `pl`. Polski i angielski rozpoznano po słowach funkcyjnych,
  resztę ręcznie. Nowa piosenka musi dostać `lang` przy imporcie, bo kolumna nie może być pusta.
- **Dostęp:** RLS włączone, bez polityk; role `anon` i `authenticated` nie mają uprawnień.
- **Sprawdzone:** suma kontrolna importu, komplet tekstów i części, zgodność tekstu wszystkich części
  oraz najbliższy sąsiad każdego z 1058 wektorów: baza i kontener dają to samo.

Podobne piosenki znajdziesz samym SQL, bez modelu: [`PODOBNE_PIOSENKI.md`](PODOBNE_PIOSENKI.md).
49 tekstów to streszczenia (`lyrics_status = 'paraphase'`), przy podobieństwach je pomijaj.

Pytanie słowami zamienia się na wektor tym samym modelem, z przedrostkiem `query: `. Potem:

```sql
select lyrics_id, max(1 - (embedding <=> '[...]'::vector)) as podobienstwo
from lyrics_chunks where lang = 'pl' group by lyrics_id order by podobienstwo desc limit 20;
```

## Uwaga: model trzyma się języka pytania

Dwanaście pytań zadanych po polsku i te same po angielsku, pierwsza dziesiątka na każde:

| | Pytania po polsku | Pytania po angielsku |
|---|---|---|
| Polskie piosenki na 120 miejsc | 110 | 0 |
| Różne piosenki na 120 miejsc | 70 | 102 |

- Polskich tekstów jest ok. 252 z 939 (liczone po polskich znakach).
- Listy dla tego samego pytania w dwóch językach prawie się nie pokrywają: razem 2 wspólne pozycje na 120.
- Po polsku jedna piosenka (`lyrics-000103`) weszła do dziesiątki przy 11 z 12 pytań.

**Pytaj w obu językach** i bierz początek każdej listy osobno. Podobieństw z dwóch list nie porównuj
wprost. To pomiar zachowania modelu, a nie test trafności: tego dla piosenek jeszcze nie było.
