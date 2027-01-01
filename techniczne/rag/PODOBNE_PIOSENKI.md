# Podobne piosenki: szukanie wektorami

Wersja: 01.02 · Data: 2027-01-01

Podobnych piosenek szukaj wektorami, nie tagami. Tagi obejmują tylko te pojęcia, które człowiek i AI
uznali za potrzebne; wektor powstaje z całego tekstu.

**Wystarczy sam SQL.** Pytanie słowami trzeba najpierw zamienić na wektor tym samym modelem, poza
bazą. Piosenka ma już swój wektor w tabeli `lyrics_chunks`, więc porównanie robi sama baza: z telefonu,
z claude.ai i z komputera, bez modelu.

## Zapytanie: najbliższe jednej piosence

```sql
with streszczenia as (
  select lyrics_id from middle_end where lyrics_status = 'paraphase'
), wzor as (
  select lyrics_id, embedding from lyrics_chunks
  where lyrics_id = (select lyrics_id from middle_end
                     where title_original ilike 'Space Oddity%' and lyrics_id is not null limit 1)
), wynik as (
  select c.lyrics_id, max(1 - (c.embedding <=> w.embedding)) as podobienstwo
  from wzor w join lyrics_chunks c on c.lyrics_id <> w.lyrics_id
  where c.lyrics_id not in (select lyrics_id from streszczenia)
  group by c.lyrics_id
)
select round(podobienstwo::numeric, 3) as podobienstwo,
       (select min(artist_original || ' — ' || title_original) from middle_end m
        where m.lyrics_id = wynik.lyrics_id) as piosenka
from wynik order by wynik.podobienstwo desc limit 10;
```

Te same odległości dla wszystkich par są policzone w tabeli `lyrics_distances` (`lyrics_a < lyrics_b`,
`distance` = 1 − podobieństwo). Przydaje się do pytań o wiele piosenek naraz.

## Zapytanie: najbliższe w drugim języku

Surowe wektory trzymają się języka: tylko ok. 3% najbliższych sąsiadów jest w innym. Trzeba od każdego
wektora odjąć średnią jego języka. To też robi sama baza:

```sql
with j as (
  select c.lyrics_id, c.embedding,
         case when (select count(*) from regexp_matches(l.lyrics_text, '[ąćęłńóśźż]', 'gi')) > 5
              then 'pl' else 'inny' end as jezyk
  from lyrics_chunks c join lyrics l using (lyrics_id)
  where not exists (select 1 from middle_end m
                    where m.lyrics_id = c.lyrics_id and m.lyrics_status = 'paraphase')
), s as (
  select jezyk, avg(embedding) as srednia from j group by jezyk
), c as (
  select lyrics_id, jezyk, embedding - srednia as e from j join s using (jezyk)
)
select b.lyrics_id, max(1 - (a.e <=> b.e)) as podobienstwo
from c a join c b on b.jezyk <> a.jezyk
where a.lyrics_id = 'lyrics-000211'
group by b.lyrics_id order by podobienstwo desc limit 5;
```

## Podobne, choć to inne piosenki

Miejsce po tagach: które miejsce zajmuje druga piosenka, a które pierwsza, gdy podobieństwo liczyć
wspólnymi tagami. Wektory dały w tych parach 1. miejsce, gdy szukać od przynajmniej jednej z dwóch
piosenek (przy parach polsko-angielskich: wśród piosenek w drugim języku).

| Para | Co je łączy | Wspólne słowa | Miejsce po tagach |
|---|---|---|---|
| Peter Schilling, „Major Tom” · David Bowie, „Space Oddity” | ten sam Major Tom, niemiecki i angielski | 3% | 2 i 2 |
| America, „A Horse with No Name” · Bajm, „Nie ma wody na pustyni” | wędrówka przez pustynię | 0% | 152 i 97 |
| Gotye i inni, „Army Dreamers” · „Orszaki, dworaki” | młodzi, którzy giną na wojnie | 0% | 53 i 59 |
| Lorde, „Royals” · Maja Kleszcz, „Damą Być” | marzenie o luksusie bez pieniędzy | 0% | 1 i 1 |
| Foster The People, „Pumped Up Kicks” · Kovacs, „I Better Run” | ucieczka przed strzałem | 34% | 1 i 5 |
| Polo & Pan, „Dorothy” · Of Monsters and Men, „Dirty Paws” | baśń pełna zwierząt | 5% | 8 i 26 |
| Woźniak, „Zegarmistrz światła” · Andrzejczak, „Noc komety” | wizja końca i światło | 14% | 72 i 89 |

Wspólne słowa liczone od co najmniej trzech liter, względem krótszego słownika. Tagi też czasem
trafiają, np. przy „Royals” i „Damą Być”.

## Ta sama piosenka w wersjach i coverach

- **28 grup** niemal identycznych tekstów, razem 62 teksty (co najmniej 60% wspólnych słów i wysokie
  podobieństwo wektorów). W każdej grupie najbliższym sąsiadem jest inny tekst z tej samej grupy.
- **35 tekstów** jest już w bazie wspólnych dla kilku nagrań, np. „Wonderful Life” (Hundreds, Katie
  Melua), „Już nie ma dzikich plaż” (Irena Santor, Bajzel), „Hunter” (Deep Throat Choir, Hotel Torino).

| Piosenka | Wykonania o osobnym tekście w bazie |
|---|---|
| Your Woman | White Town (dwie wersje), Cats On Fire, GYM |
| Jolene | The White Stripes, Miley Cyrus, Radical Face |
| Summer Wine | Nancy Sinatra i Lee Hazlewood, Ville Valo i Natalia Avelon, Alex Kapranos i Clara Luciani |
| Walk on the Wild Side | Lou Reed, Natalia Mateo, Tok Tok Tok |
| The Sound of Silence | Carmen McRae, Disturbed |
| Dance Me to the End of Love | Leonard Cohen, Zorita |
| Golden Brown | The Stranglers, The Secret Sea, kebe |
| Seven Nation Army | The White Stripes, remiks The Glitch Mob |
| I Follow Rivers | Dionysos, Marika Hackman |
| Money | Pink Floyd, Indra Rios-Moore |
| Close To Me | The Cure, Pyeng Threadgill |
| Truth | Alex Ebert, Faada Freddy |
| You Showed Me | Jakob Dylan i Cat Power, Trinidad Senolia |
| Nothing Breaks Like a Heart | Mark Ronson i Miley Cyrus, Damiano David |
| St. James Infirmary | Hugh Laurie, Jools Holland i Tom Jones |
| Długość dźwięku samotności | Myslovitz, Artur Rojek |
| Nim wstanie dzień | Edmund Fetting, Nosowska |
| Pożegnanie z bajką | Zdzisława Sośnicka, Coma |

Pozostałe grupy to remiksy i wersje tego samego wykonawcy. **Cover w innym języku** też się znajduje:
„La Vie en rose” po angielsku (Daniela Andrade) i po francusku (Iggy Pop) są dla siebie na 1. miejscu.

## Co psuje wyniki

- **Streszczenia zamiast słów:** patrz niżej. Oba zapytania je pomijają.
- **Tytuł** wchodzi do wektora, więc dopiski „Remaster” i „Live” trochę zbliżają. Pary z tabeli wyżej
  sprawdzono także na wektorach bez tytułów: są na pierwszym lub drugim miejscu, a „Royals” na trzecim.
- **Powtarzane słowa:** „Smalltown Boy” i „Barricades” łączy głównie refren „run away”.
- **Rzadkie języki** skupiają się razem niezależnie od treści.

## Streszczenia: analizy rób na piosenkach ze słowami

49 tekstów to streszczenia, a nie słowa (`middle_end.lyrics_status = 'paraphase'`). Wychodzą podobne do
siebie nawzajem ze względu na styl, w jakim są pisane: 84% ich najbliższych sąsiadów to inne streszczenia.

**Analizy rób na piosenkach, które mają słowa.** Jest ich 890 i to w zupełności wystarcza. Streszczeń nie
doklejaj na siłę.

Treść w streszczeniach jest, tylko zasłania ją styl. W próbie na 12 piosenkach streszczenie wskazało
właściwą piosenkę w pierwszej piątce raz, a po odjęciu średniej stylu i języka 7 razy.

## Do sprawdzenia w danych

- Joe Bel: „Hit the Roads” (`lyrics-000285`) i „No, No” (`lyrics-000385`) mają prawie ten sam tekst.
  Refren „No, no” wskazuje, że błędny jest tekst przy „Hit the Roads”.
- Sześć tekstów nie ma przypisanego utworu: `lyrics-000429`, `000586`, `000764`, `000825`, `000839`,
  `000858`. Pierwszy to „Nim wstanie dzień”, drugi „Ievan polkka”, trzeci „California Dreamin'”.

Danych w bazie nie zmieniono.
