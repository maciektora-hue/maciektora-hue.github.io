> **Aktualizacja 2026-09-15:** integracja Turso została wycofana. Fragmenty poniżej opisujące Turso/libSQL i dawne workflowy są historyczne i nie mogą służyć jako instrukcje wykonawcze. Obecny backend korzysta wyłącznie z `SUPABASE_DATABASE_URL` (PostgreSQL). Aktualna konfiguracja: `piosenki/app.py`, `piosenki/schema_view.py`, `render.yaml`.

# SOL — DOKUMENTACJA KATALOGÓW — AKTUALNA

Wersja 02.29 · 2027-01-01
Dokument nadrzędny: `SOT-SOA-AKTUALNA.md` — przy sprzeczności rozstrzyga on.
Status: AKTUALNY OPIS STANU REPOZYTORIUM
Data zebrania: 2026-09-11
Źródło: WYŁĄCZNIE aktualny GitHub `maciektora-hue/maciektora-hue.github.io`, branch `main`

> **Dla kolejnych czatów i agentów:** jeżeli pracujesz z pamięcią poprzednich sesji, kilkadziesiąt
> ścieżek plików zmieniło się 2026-09-19. Zanim ruszysz pliki, przeczytaj
> `SOL_INFORMACJA-PO-SPRZATANIU-AKTUALNA.md`. Przy sprzeczności między pamięcią a repozytorium
> rozstrzyga repozytorium.

## 0.1. Konwencja adresów i nazw plików

Obowiązuje w całym repozytorium. Przepisana 2026-09-20 po stwierdzeniu, że poprzednia
wersja tej sekcji mówiła rzecz odwrotną do intencji autora repozytorium.

**Stały jest ADRES, nie nazwa pliku.** To jest cała reguła i z niej wynika reszta.

Każdy tekst przeznaczony dla czytelnika ma **wejście katalogowe bez wersji**, na przykład
`audhd/psychodynamika-cbt/`, `rosja/putin-cornered/`, `rownania/navier-stokes/`.
Wejście jest stubem: przekierowuje na plik bieżący i przenosi `#kotwicę`.
**Tylko ten adres jest rozsyłany na zewnątrz.**

**Nazwa pliku jest wewnętrzna.** Może zawierać numer wersji, datę, autora, `ZAMROZONE`,
`NIE-PUBLIKOWAC` czy cokolwiek innego, co pomaga w pracy. Nikt tego nie zobaczy, bo nikt
nie dostaje linku do pliku — dostaje link do wejścia.

**Wersja i data żyją też w nagłówku dokumentu**, tuż pod `<h1>`, w formacie `XX.YY` oraz
`yyyy-mm-dd`. Drobna korekta podnosi `YY`, przebudowa `XX`. Nagłówek jest źródłem prawdy
o wersji; nazwa pliku jest wygodą.

**Przy nowym wydaniu** powstaje plik o nowym numerze, a wejście zostaje przepięte na niego.
Adres się nie zmienia, więc rozesłany link żyje dalej.

### Czego pilnuje strażnik

`.github/scripts/check_stable_www.py`, siedem reguł, każde naruszenie to czerwone CI:

1. brak martwych linków wewnętrznych;
2. każdy stub przekazuje `#kotwicę` dalej — sam `meta refresh` gubi fragment;
3. stały adres nigdy nie jest kopią treści, tylko przekierowaniem;
4. **plik z wersją lub datą w nazwie musi mieć stałe wejście katalogowe**;
5. dokumentacja nie linkuje do nieistniejących plików.
6. **stałe wejście wskazuje na najnowsze wydanie** — nie na poprzednie;
7. **numer wersji w nazwie pliku zgadza się z numerem w dokumencie**.

Reguły 6 i 7 dodane 2026-09-20. Domykają jedyną dziurę, jaka w tym układzie została: przepięcie
wejścia po podbiciu wersji jest ruchem ręcznym, a zapomniane przepięcie **nie łamie żadnej
z reguł 1–5**. Adres działa, kotwica działa, nikt nie widzi 404 — tylko czytelnik dostaje stary
tekst. To jedyny błąd w tym zestawie niewidoczny z zewnątrz, więc musi go łapać maszyna.

Reguła 7 rozstrzyga też, co jest źródłem prawdy o wersji: **jawny zapis `Wersja: XX.YY`**
w nagłówku albo stopce dokumentu. Numer doklejony do `<title>` jest ozdobnikiem i bywa
nieodświeżony — pierwsze uruchomienie reguły wykryło dokładnie taki przypadek w długiej liście
publikacji: stopka i nazwa pliku mówiły 4.01, tytuł został na 4.00.

Reguła 4 została odwrócona 2026-09-20. Wcześniej brzmiała „plik treściowy nie ma wersji
w nazwie" — czyli ścigała cechę nieszkodliwą i wymagała 45 wyjątków dla dominującego
wzorca repozytorium. Szkodzi nie wersja w nazwie, tylko **brak stałego adresu**: dopiero
wtedy kolejne wydanie zabija rozesłany link. To jest usterka, od której cała sprawa się
zaczęła — eseje o Navierze–Stokesie stały pod wersjonowanymi nazwami i nic na nie nie
wskazywało. Po odwróceniu reguły lista wyjątków skurczyła się z 45 do 12.

### Czego stałego wejścia się NIE daje

Świadomie, 38 plików: szablony Jinja w `piosenki/templates/`, widoki serwowane przez
Flask, narzędzia w `techniczne/`, mapy kotwic, zawartość `osierocone-html/`, archiwum
w `dokumentacja-archiwalna/` oraz jedenaście oryginałów bez kotwic w `rosja/`, których
bliźniaki `-anchory` mają już własne adresy. Te dwanaście, które reguła 4 mimo to łapie,
siedzi na liście wyjątków z uzasadnieniem.

### Pliki bez wersji w nazwie — czy przerabiać

Nie. **Nazwa bez wersji jest w pełni legalna** i sama w sobie jest stabilna, więc reguła 4
jej nie dotyczy. Dziewiętnaście plików przemianowanych 2026-09-19 zostaje tak, jak jest.

Decyzja z 2026-09-20, uzasadnienie: migracja z powrotem nie daje nic poza ryzykiem.
Nadanie im wersji w nazwie nie poprawi ani jednego adresu, bo wejścia już mają, a w
`rownania/` dotknęłaby jedynych czterech adresów w całym repozytorium, które zostały
rozesłane na zewnątrz. Większość tych tekstów — dziewięć o klastrowaniu audio, trzy
archiwalne — jest w praktyce zamrożona i nowego wydania nie doczeka.

**Kiedy plik przechodzi na nazwę z wersją:** w momencie, w którym faktycznie dostaje nowe
wydanie. Wtedy powstaje plik z numerem, wejście zostaje przepięte, a stara nazwa znika —
chyba że ten konkretny adres został komuś wysłany, i wtedy zostaje po niej stub.

### Stuby pod starymi nazwami

Zostają **wyłącznie tam, gdzie adres został rozesłany, zanim powstało wejście**. W praktyce
cztery pliki w `rownania/`. Reszta historycznych stubów została skasowana 2026-09-20, bo
tamtych adresów nikt nigdy nie dostał. Stub pod wersjonowaną nazwą jest łatką na wysłany
link, nie wejściem — strażnik go jako wejścia nie liczy.

## 0.2. Rejestr rozesłanych adresów archiwalnych

Poniższe adresy zostały przekazane osobom trzecim, zanim nazwy plików zostały ustabilizowane.
Stojące pod nimi stuby są **trwałe** i nie podlegają sprzątaniu.

- `rownania/navier-stokes-esej-dla-niematematyka-v02_00-2026-09-09.html`
- `rownania/CLAUDE_rownania-metafizyka-i-komisja-v01_02-2026-09-03.html`

Ich angielskie odpowiedniki nie były rozsyłane pojedynczo, ale były osiągalne z publicznej nawigacji
`rownania/navier-stokes/index-en.html` i `rownania/dziesiec-rownan/index-en.html`, więc mogły zostać
zaindeksowane lub dodane do zakładek przez kogokolwiek. Ich stuby też zostają.

Dla kontrastu: adresy CV z numerem wersji w nazwie (`cv/CLAUDE_Maciej-Tora-AI-CV-v07_12-*`,
`v07_13-*` oraz `cv/CLAUDE_seventeen-and-seventeen-ai-concepts-EN-v08_07-*`) **nigdy nie zostały
nikomu przekazane**. Ich stuby zostały utworzone 2026-09-19 i usunięte tego samego dnia,
gdy tylko to ustalono. Nie należy ich odtwarzać.

**Anchory muszą przetrwać przekierowanie.** Każdy stub przekazuje dalej fragment adresu:

```html
<script>location.replace('cel.html' + location.hash);</script>
```

Sam `<meta http-equiv="refresh">` gubi `#anchor`, więc nie wystarcza i nie może być jedynym
mechanizmem przekierowania. Zostaje w stubach jako zapas dla wyłączonego JavaScriptu.
Stuby mają też `rel="canonical"` na cel oraz `robots: noindex`, żeby nie konkurować
w wyszukiwarce z adresem właściwym.

## 0.2.1. Poczekalnie: gdzie ląduje to, co przestało być potrzebne

W tym repozytorium **nie kasuje się plików** dlatego, że akurat wyglądają na zbędne.
Zamiast tego przenosi się je do jednej z trzech poczekalni, każda z własnym README:

| Katalog | Na co |
|---|---|
| `osierocone-html/` | pliki HTML poza aktualną nawigacją |
| `dokumentacja-archiwalna/` | stare dokumentacje, raporty, opisy architektury |
| `dane-archiwalne/` | dane: CSV, TSV, zrzuty baz, narzędzia zakończonych migracji |

Sens jest jeden: **główna część repozytorium ma pokazywać stan bieżący**, a nie warstwy
osadzone po kolejnych zakończonych operacjach. Plik w poczekalni nadal istnieje, nadal jest
w historii i nadal można po niego sięgnąć — po prostu przestał udawać element działającego systemu.

Przeniesienie do poczekalni nie wymaga pewności, że plik jest zbędny. Usunięcie — wymaga,
i następuje dopiero przy przeglądzie, z datą zapisaną w README danej poczekalni.

2026-09-19 do `dane-archiwalne/` trafił katalog `walkaosql/`: zrzut starej bazy i narzędzia
hurtowego importu do Supabase, zakończonego 2026-09-12. Kod w `piosenki/` powołuje się na tę
ścieżkę wyłącznie w komentarzach wyjaśniających pochodzenie danych i niczego stamtąd nie czyta.

## 0.2.2. Granica ujednolicania

Konwencje z sekcji 0.1 istnieją po to, żeby **coś działało**: żeby rozesłany link nie umarł,
żeby anchor przetrwał przekierowanie, żeby jedna treść nie miała dwóch źródeł.
Nie istnieją po to, żeby wszystko wyglądało tak samo.

**Test przed każdym ujednolicaniem:** co konkretnie się zepsuje, jeżeli tego nie zrobię?
Jeżeli odpowiedź brzmi „nic, tylko będzie nierówno” — **nie robić**.
Refaktor dotykający setek plików ma realny koszt: ryzyko, czas i szum w historii.
Różnorodność, która nikogo nie boli, jest tańsza.

Rzeczy w tym repozytorium **celowo nieujednolicone**, i tak mają zostać:

- **Prefiksy `SOL_`, `CLAUDE_`, `ESEJ_`, `POWIESC_`** — niosą informację o autorze albo gatunku.
  Zdjęcie ich dla symetrii skasowałoby dane.
- **Wygląd działów** — `rownania/` jest ciemne i zielone, `audhd/apendyks1` biały i szeryfowy.
  To nie jest niedoróbka, tylko różne teksty o różnym charakterze.
- **Workflowy z filtrem `paths` wskazującym na sam siebie** — nieelegancka sztuczka na ręczne
  wyzwalanie, ale działa i nikomu nie szkodzi.
- **44 pliki z wersjami w nazwach** — patrz sekcja 0.1 i lista wyjątków.

Zasada w jednym zdaniu: **ujednolica się to, co się psuje; resztę zostawia się w spokoju.**

## 0.3. Czym jest CI i czego pilnuje w tym repozytorium

**CI** to skrót od *Continuous Integration*. W praktyce: robot, który po każdym zapisie do repozytorium
sam odpala zestaw sprawdzeń, zamiast liczyć na to, że ktoś zrobi je ręcznie i o niczym nie zapomni.
Technicznie są to GitHub Actions, czyli pliki w `.github/workflows/`.

W tym repozytorium CI robi trzy rzeczy:

1. `pages build and deployment` — przebudowuje stronę i wystawia ją na `maciektora-hue.github.io`.
   To jest to, co sprawia, że zmiana w repozytorium staje się widoczna w przeglądarce.
2. `Konwencja stałych adresów WWW` — strażnik opisany w sekcji 0.1, kod w `.github/scripts/check_stable_www.py`.
3. `Podtrzymanie API i bazy` — codzienny ping `/health`, żeby darmowy Supabase nie wszedł w 7-dniową pauzę. Nie usuwa zimnego startu Render.

**Zielone CI nie znaczy, że strona jest dobra.** Znaczy tylko tyle, że deploy się udał i że sprawdzane
reguły nie zostały złamane. Treści nikt nie ocenia.

### Czego strażnik świadomie NIE sprawdza

**CI nie weryfikuje, czy anchor wskazywany przez link faktycznie istnieje w pliku docelowym.**
To decyzja projektowa, nie luka do załatania. Nie należy tego dodawać.

Anchor, który nie ma odpowiednika w tekście, jest **inną kategorią problemu** niż pozostałe reguły.
Można świadomie napisać link do `#sekcja-15`, której jeszcze nie ma, bo tekst dopiero powstaje,
albo zostawić anchor po sekcji, która została przeniesiona. Przeglądarka po prostu otworzy stronę
od góry i nikomu nic się nie stanie. To nie jest awaria: to co najwyżej niedokończony tekst,
a o niedokończonych tekstach nie rozstrzyga robot.

Reguły, których strażnik pilnuje, mają inną naturę: łamią się **po cichu i nieodwracalnie dla kogoś z zewnątrz**.
Martwy link daje 404. Zgubiony fragment adresu przy przekierowaniu wyrzuca czytelnika na górę dokumentu,
którego nie zamawiał. Kopia treści pod drugim adresem rozjeżdża się bez żadnego sygnału błędu.
Tego nie widać gołym okiem i nikt tego nie zauważy, dopóki nie będzie za późno.

Różnica w jednym zdaniu: **strażnik pilnuje adresów, nie kompletności tekstu.**

Rozróżnienie **anchor w stubie** kontra **istnienie anchora w tekście**:

- przekazywanie `#anchor` przez przekierowanie — **sprawdzane**, bo to mechanika adresu i łamie się niewidocznie,
- istnienie `id="anchor"` w pliku docelowym — **nie sprawdzane**, bo to stan tekstu i jego brak nikogo nie blokuje.

## 0. Zakres i zasada

Ten dokument opisuje publiczne katalogi i ich aktualną rolę w jednym repozytorium GitHub Pages.

Nie korzysta z Biblioteki ChatGPT ani ze starych kopii lokalnych.

Osobna aktualna dokumentacja audio istnieje w:

`SOL_DOKUMENTACJA-AUDIO-AKTUALNA.md`

Aktualna dokumentacja playlist istnieje w:

`SOL_DOKUMENTACJA-PLAYLISTY-AKTUALNA.md`

Dlatego tutaj katalog `piosenki/` jest opisany na poziomie całego działu, a nie ponownie na poziomie szczegółowego modelu audio lub playlist.

Jeżeli stara notatka techniczna jest sprzeczna z aktualnym kodem lub aktualnym `index.html`, stan bieżącego repozytorium ma pierwszeństwo.

---

# 1. Root repozytorium

Repozytorium:

`maciektora-hue/maciektora-hue.github.io`

Publiczny adres GitHub Pages:

`https://maciektora-hue.github.io/`

Główny `index.html` jest bramą do sześciu publicznych wejść:

1. `cv/`
2. `rownania/`
3. `rosja/`
4. `audhd/`
5. `piosenki/`
6. `techniczne/`

Root ma także `index-en.html` jako wersję angielską.

Założenie publicznego wejścia jest proste: jedno repozytorium, sześć działów, bez wspólnego rozbudowanego menu.

---

# 2. `cv/`

## Rola

Publiczna część zawodowa.

Główny katalog ma:

- `cv/index.html`
- `cv/index-en.html`
- aktualne wersjonowane pliki CV,
- podkatalog `cv/cv/`
- podkatalog `cv/seventeen-and-seventeen/`

## Główna brama

`cv/index.html` prezentuje dwie głębokości czytania:

1. **The CV** — bezpośredni obraz zawodowy;
2. **Seventeen & Seventeen** — głębsza warstwa pojęć, metod i logiki stojącej za CV.

## Stabilne wejście do CV

`cv/cv/index.html` jest aliasem / przekierowaniem do aktualnego pliku CV.

W obecnym stanie wskazuje:

`Maciej-Tora-AI-CV.html`

Nazwa pliku docelowego jest stała i nie zmienia się przy kolejnych wersjach CV.
Numer wersji i data żyją w nagłówku wewnątrz dokumentu.
Dzięki temu stałe są oba adresy naraz: publiczny `/cv/cv/` i bezpośredni adres pliku.

## Seventeen & Seventeen

`cv/seventeen-and-seventeen/index.html` jest osobnym, stabilnym wejściem do materiału pogłębiającego profil zawodowy.

Wskazuje na `seventeen-and-seventeen-ai-concepts-EN.html`.

Do 2026-09-19 ten plik nie był przekierowaniem, tylko pełną kopią treści pod stabilnym adresem.
Oznaczało to dwa źródła prawdy gotowe rozjechać się przy pierwszej edycji jednego z nich.
Obecnie jest przekierowaniem, tak jak `cv/cv/index.html`.

## Charakter techniczny

Ten dział jest zasadniczo statyczny: HTML na GitHub Pages, bez własnej kolekcji w `content_*` i bez własnej warstwy SQL opisanej w aktualnym kodzie backendu.

---

# 3. `rownania/`

## Rola

Publiczny dział matematyka / fizyka / AI.

Własnej strony działu nie ma od 2026-12-31. `rownania/index.html` i `rownania/index-en.html`
tylko przekierowują na stronę główną, bo oba teksty mają tam własne kafelki.

## Dwa główne wejścia

Strona główna prowadzi wprost do:

1. `rownania/dziesiec-rownan/`
   - polskie i angielskie wejście,
   - stabilny adres do tekstu o dziesięciu równaniach;

2. `rownania/navier-stokes/`
   - polskie i angielskie wejście,
   - stabilny adres do eseju o Navier–Stokes, AI i sporze o autorstwo.

W katalogu pozostają także wersjonowane pliki źródłowe obu tekstów.

## Charakter techniczny

To statyczny dział GitHub Pages. W aktualnym backendzie nie ma osobnej kolekcji SQL `rownania` ani endpointu dedykowanego temu katalogowi.

---

# 4. `rosja/`

## Rola

Publiczny dział strategiczny „Rosyjska Kolumbryna”.

Ma własne:

- `index.html`
- `index-en.html`
- teksty źródłowe,
- stabilne aliasy URL,
- mapy sekcji i anchorów,
- skrypty audytowe i pomocnicze,
- warstwę danych w wspólnym SQL `content_*`.

## Stabilne URL-e

Aktualna warstwa techniczna używa krótkich, stałych publicznych adresów niezależnych od wersjonowanych nazw plików.

Wśród nich są m.in.:

- `/rosja/mapa/`
- `/rosja/niebo/` i `/rosja/niebo/index-en.html` (mapa 3D, opis w sekcji 9a)
- `/rosja/kolumbryna/`
- `/rosja/gradually-suddenly/`
- `/rosja/lista-celow/`
- `/rosja/przejscie-na-hurt/`
- `/rosja/audyt/`
- `/rosja/zapas-kontra-strumien/`
- `/rosja/jak-koncza-sie-panstwa/`
- `/rosja/dark-legitimacy/`
- `/rosja/disinfolklore/`
- `/rosja/disinfolklore-swot/`
- `/rosja/rosyjskie-samobojstwa/`
- `/rosja/putin-cornered/`
- `/rosja/jalta-3/`
- `/rosja/jalta-3-apendyks/`
- `/rosja/ropa-gaz/`
- `/rosja/monopole/`

Aliasy zachowują fragment `#anchor`.

## Mapy struktury

W repo znajdują się m.in.:

- `rosja/SOL_mapa-sekcji-z-opisami.tsv`
- `rosja/SOL_mapa-sekcji-i-anchorow-rosja.tsv`
- `rosja/SOL_mapa-sekcji-z-opisami.html`
- `rosja/SOL_mapa-struktury-A1-z-opisami.tsv`
- mapy tematów PL/EN,
- opisy sekcji A1–A7, D1–D7, E1–E2.

Historycznie TSV były źródłem importu. Po migracji `content_*` SQL jest źródłem prawdy dla wspólnej struktury treści; TSV pełnią rolę źródeł migracyjnych / eksportów / materiałów pomocniczych zależnie od pliku.

## A1 i TOMY

Dokument A1 ma dodatkowy poziom struktury:

- 9 TOMÓW,
- TOMY nie są H1–H6,
- w SQL są reprezentowane jako `section_kind = 'volume'`,
- mają własne anchory i uczestniczą we wspólnej hierarchii `content_sections`.

`content_structure.py` utrzymuje dla A1 osobny `structure_order`, żeby TOMY i nagłówki mogły istnieć w jednym porządku strukturalnym bez niszczenia pierwotnego `section_order` nagłówków.

## Wspólna baza treści

W SQL kolekcja ma identyfikator:

`rosja`

Pierwotna migracja V1 zakładała:

- 16 dokumentów,
- 620 sekcji typu `heading`.

Późniejsza struktura dodaje 9 węzłów typu `volume` w A1.

Dane `rosja` są wystawiane przez wspólne endpointy `/api/content/...` i widoczne w `techniczne/content-explorer.html`.

---

# 5. `audhd/`

## Rola

Publiczna mapa tekstów o AuDHD.

Katalog ma:

- `audhd/index.html`
- `audhd/index-en.html`
- źródłowe wersjonowane HTML-e,
- krótkie stabilne aliasy,
- mapę sekcji i anchorów,
- narzędzia audytowe,
- wspólną warstwę SQL `content_*`.

## Nawigacja publiczna

Główny `audhd/index.html` jest mapą wejść tematycznych, nie liniowym spisem książki.

Prowadzi m.in. do stabilnych wejść:

- `/audhd/co-to-znaczy/`
- `/audhd/po-ludzku/`
- `/audhd/cechy/`
- `/audhd/po-diagnozie/`
- `/audhd/20-prac/`
- `/audhd/niebo/` i `/audhd/niebo/index-en.html` (mapa 3D, opis w sekcji 9a)

oraz do dalszych tekstów i bezpośrednich fragmentów przez anchory.

## Stabilne URL-e i anchory

Warstwa aliasów została zbudowana tak, aby:

- publiczny URL był niezależny od wersjonowanej nazwy pliku,
- `location.hash` zachowywał dowolny fragment,
- nie trzeba było ręcznie wpisywać wszystkich anchorów do aliasu.

## Mapa sekcji

Główny plik mapy w repo:

`audhd/SOL_mapa-sekcji-i-anchorow-audhd.tsv`

Istnieje też publiczna mapa:

`audhd/SOL_mapa-sekcji-i-anchorow-audhd.html`

## Wspólna baza treści

W SQL kolekcja ma identyfikator:

`audhd`

Pierwotna migracja V1 zakładała:

- 18 dokumentów,
- 338 sekcji typu `heading`.

Stan 2027-01-01: 17 dokumentów, 349 sekcji.

- AU11 (opracowanie cech): tytuły 63 cech w SQL są takie jak w nagłówkach strony, bez etykiet rodzaju dowodów i częstości.
  Etykiety („badania”, „bardzo częste”) są tylko w HTML, w `span.tag` i `span.freq`.
- AU01, wycofana wersja robocza „63 cechy — rdzeń czy maskowanie”, usunięta z SQL 2027-01-01. Numeru nie używaj ponownie.
- AU03 i AU04, starsza wersja dziesięciu równań po angielsku i po polsku, usunięte z SQL i z map `audhd/` 2027-01-01.
  Aktualny tekst to TK12 w kolekcji `teksty`, adres `rownania/dziesiec-rownan/`; `audhd/rownania/` tylko tam przekierowuje.
  Migawka starszej wersji leży w `osierocone-html/audhd/`. Numerów nie używaj ponownie.

Późniejsze operacje uzupełniły opisy i tłumaczenia, które są obsługiwane przez aktualny model `content_sections` i Content Explorer.

Dane `audhd` są wystawiane przez te same wspólne endpointy `/api/content/...` co `rosja`.

---

# 6. `piosenki/`

## Rola całego katalogu

Publiczny dział analizy piosenek oraz jednocześnie katalog backendu Flask/Render obsługującego wspólną bazę Turso.

To ważne rozróżnienie:

`piosenki/` jest jednocześnie:

1. publicznym działem GitHub Pages;
2. katalogiem kodu backendowego uruchamianego przez Render;
3. miejscem części schematów, migracji i kodu wspólnej warstwy SQL.

Nie jest osobnym repozytorium.

## Publiczna brama

`piosenki/index.html` ma obecnie trzy główne wejścia:

1. `slowa.html` — tekst, semantyka, tagi, czas;
2. `audio.html` — sygnał, cechy audio, sanityzacja i mapa akustyczna;
3. `playlisty.html` — read-only viewer playlist i ich relacji z kanonicznymi utworami.

Wersja angielska korzysta odpowiednio z `index-en.html` i `playlisty-en.html`.

## Gałąź Słowa

`piosenki/slowa.html` opisuje system:

- kanonicznych utworów,
- tekstów,
- tagów semantycznych,
- osi, grup i rodzin,
- zmian w czasie zdarzeniowym,
- relacji między tagami,
- hipotez analitycznych.

Dane źródłowe są w SQL, a obliczenia statystyczne wykonuje Python po stronie Rendera.

Aktualne strony serwerowe obejmują m.in.:

- `/statystyki/czas`
- `/statystyki/kierunek`
- `/statystyki/relacje`
- `/statystyki/hipotezy`
- `/statystyki/13`

Podstrona `piosenki/dwie-odleglosci/` (po polsku i angielsku, wspólny skrypt): wyspa brzmienia → piosenka → siedem najbliższych
po wektorach słów, z wyspą albo mostem. Dane z `piosenki/podobne_slowa.py`: `GET /api/piosenki/wyspy`
i `GET /api/piosenki/podobne-slowa/<utwu_id>`. Miejsce na mapie pochodzi z playlist wysp, mostów
i peryferii. Nagranie z historycznego zbioru `v08` bez takiej playlisty ma opis „Strefa przejściowa”,
a dodane później „Poza mapą”. API nie zwraca słów piosenek.
Przy wyniku stoi odległość (1 − podobieństwo) i jej opis według subiektywnej skali; progi i angielskie nazwy miejsc są w `skala.js`.

Podstrona `piosenki/kropki-i-kreski/` (po polsku i angielsku, wspólny skrypt): wszystkie piosenki z mapy brzmienia jako kropki, a bliskie
słowa jako kreski. Dane: `GET /api/piosenki/mapa-slow` z tabeli `lyrics_distances`, w której jest każda para tekstów.
Po dodaniu piosenki albo zmianie jej wektora uruchom jeszcze raz `INSERT`
z `piosenki/migrations/2027-01-01-lyrics-distances.sql`. Układ kropek jest schematem liczonym w przeglądarce.

## Gałąź Audio

Szczegółowa aktualna dokumentacja jest w root repo:

`SOL_DOKUMENTACJA-AUDIO-AKTUALNA.md`

Nie należy rekonstruować jej z wcześniejszych plików roboczych.

## Warstwa playlist

Pełna aktualna dokumentacja:

`SOL_DOKUMENTACJA-PLAYLISTY-AKTUALNA.md`

Viewer PL/EN czyta dane z `GET /api/playlisty` i korzysta z nowej warstwy:

```text
playlist → playlist_item → external_track → external_track_utwu → middle_end
```

Aktualny stan live:

- 9 playlist;
- 919 pozycji;
- 636 `external_track`;
- 543 jawne relacje do `utwu_id`;
- 95 pozycji bez `utwu_id`, reprezentujących 93 różne `external_track`.

Wszystkie 9 obecnych playlist ma tag `owner:maciek-tora`.

`AllTimeBestSpotify` ma zapisany bezpośredni link Spotify i viewer pokazuje go jako klikalny przycisk.

Nowy importer zgodny z warstwą `external_track` nie jest jeszcze gotowy.

## Backend

Główna aplikacja:

`piosenki/app.py`

Endpoint playlist jest rejestrowany przez:

`piosenki/playlist_api.py`

Dodatkowy endpoint Content Explorer jest rejestrowany przez:

`piosenki/content_explorer_app.py`

Kod wspólnego modelu treści znajduje się m.in. w:

- `piosenki/content_store.py`
- `piosenki/content_structure.py`
- `piosenki/SOL_content-schema.sql`
- `piosenki/SOL_content-sql-specyfikacja-plan.md`
- `piosenki/SOL_content-keywords-model.md`

To dlatego część „Rosja + AuDHD” technicznie mieszka w katalogu `piosenki/`: Render ma `rootDir: piosenki`, więc wspólny backend został tam umieszczony.

---

# 7. `techniczne/`

## Rola

Publiczne zaplecze przekrojowe dla całego repozytorium.

Nie jest kolejną kolekcją merytoryczną w `content_*`.

Główne pliki:

- `techniczne/index.html`
- `techniczne/index-en.html`
- `techniczne/content-explorer.html`
- `techniczne/sql-viewer.html`
- link do `piosenki/playlisty.html` / `piosenki/playlisty-en.html`
- skrypty eksportu / metryk sekcji.

## `content-explorer.html`

Publiczna, read-only przeglądarka wspólnej warstwy treści: wszystkie kolekcje z `GET /api/content`.

Czyta dane z:

`https://piosenki-api.onrender.com/api/content`

oraz endpointów kolekcji.

Pokazuje m.in.:

- dokumenty,
- hierarchię sekcji,
- tytuły PL/EN,
- opisy PL/EN,
- anchory,
- deep-linki,
- słowa kluczowe,
- metryki tekstu.

Źródłem tych danych są aktualne tabele `content_*` w Supabase.

## `sql-viewer.html`

Publiczny viewer schematu działającej bazy.

Czyta:

`/api/techniczne/schema`

Pokazuje aktualne tabele, kolumny, PK, FK, liczbę rekordów i dostępne dane o rozmiarach.

Jego celem jest pokazanie stanu faktycznej bazy, a nie rekonstrukcja ze statycznego `schema.sql`.

## Viewer playlist

Dział `techniczne/` linkuje także do publicznego viewera playlist w `piosenki/playlisty.html` i `piosenki/playlisty-en.html`.

Viewer jest read-only, czyta `GET /api/playlisty`, pokazuje tagi playlist i zewnętrzne URL-e, jeśli zostały zapisane w SQL.

---

# 8. `bledy-AI/`

## Rola

Rejestr błędów AI związanych z pracą nad tym repozytorium.

Aktualnie zawiera m.in.:

- `bledy-AI/index.html`
- `bledy-AI/SOL_bledy-AI-02-2026-09-09.md`

To nie jest kolekcja `content_*`, nie uczestniczy w modelu Rosja/AuDHD i nie jest częścią analitycznej bazy piosenek.

Jego rolą jest dokumentowanie błędów proceduralnych i technicznych, aby nie były ponownie wymyślane jako świeże innowacje.

---

# 9. `.github/`

## Rola

Automatyzacja repozytorium przez GitHub Actions.

Workflowy wykonują m.in. operacje na plikach, audyty, migracje i jednorazowe zadania techniczne.

GitHub Actions są warstwą automatyzacji i mogą łączyć się bezpośrednio z Turso w zadaniach administracyjnych, ale nie są publicznym API dla stron WWW.

Publiczny ruch WWW idzie przez Render/Flask.

---

# 9a. `niebo/`, `rosja/niebo/` i `audhd/niebo/`

Trzy mapy 3D: `niebo/` pokazuje kolekcje `teksty` i `piosenki`, `rosja/niebo/` kolekcję `rosja`,
`audhd/niebo/` kolekcję `audhd`. Gwiazda to sekcja, gwiazdozbiór to tekst.
Wszystkie trzy mają też wersję angielską w `index-en.html`.

- Tytuły, streszczenia, hasła i linki strona czyta z `/api/content/<kolekcja>/explorer`. Układ i powiązania liczy
  w przeglądarce: sekcje łączą wspólne hasła, a rzadsze hasło waży więcej.
- Nowy dokument w tych kolekcjach pojawi się sam. Krótką etykietę i kolor dostanie po dopisaniu do tablicy `OPIS`.
- Łuki między gwiazdami to powiązania między sekcjami różnych tekstów: dla każdej sekcji najwyżej trzy najbliższe.
  Im mocniejsze wspólne hasła, tym jaśniejszy łuk. Przycisk „Powiązania” je gasi. Ręcznej listy linków nie ma.
- Wszystkie strony mają wspólny silnik `niebo/niebo.js` i styl `niebo/niebo.css`. W `index.html` są tylko ustawienia: kolekcje, grupy
  kolorów i etykiety. Po zmianie silnika albo stylu podnieś `?v=` we wszystkich plikach HTML, inaczej przeglądarki pokażą starą wersję.
- Angielska wersja bierze z API tytuły, streszczenia i hasła po angielsku (`*_en`). Układ gwiazd liczą w obu językach hasła polskie,
  więc niebo wygląda tak samo. Napisy silnika są w `niebo.js` parami, polski i angielski; język wybiera atrybut `lang` strony.
- Tablica `STRONY` w `niebo/index-en.html` i `rosja/niebo/index-en.html` mówi, dokąd prowadzą linki: `en` = tekst ma `index-en.html` z tymi samymi
  kotwicami, `en0` = ma, ale bez tych kotwic, więc link otwiera początek strony, `oryg` = tekst jest od razu po angielsku. Bez wpisu
  link prowadzi do polskiego tekstu i ma dopisek „(in Polish)”. Po dodaniu angielskiej wersji tekstu dopisz go do tej tablicy.
- Przy linkach do angielskiego nieba Rosji stoi uwaga, że hasła i streszczenia są po angielsku, a same teksty tylko po polsku.
- Obrazki przy linkach na stronie głównej to `niebo/podglad.webp` i `rosja/niebo/podglad.webp`: zrzuty nieba bez napisów, wspólne dla obu
  języków. Same się nie odświeżają, więc po większej zmianie nieba zrób nowe.
- `POMIN` wyłącza dokument z mapy. Dziś nie używa go żadne niebo.
- Do `audhd/niebo/` prowadzą linki tylko z `audhd/`, zaraz pod tytułem strony polskiej i angielskiej, bo strona główna nie linkuje do AuDHD.
- W Kolumbrynie (A1) rozdziały wiszą na swoim tomie, choć w bazie tom i rozdziały leżą na jednym poziomie.
- `niebo/lib.js` to złożone w jeden plik biblioteki 3d-force-graph 1.82.0 i three.js 0.188.0 (obie MIT). Nie edytuj go ręcznie.

---

# 9b. `sutra-serca/`

Sutra Serca: sanskryt, tybetański, polska wymowa i dwa polskie przekłady. Podstrona `sutra-serca/sznurek/`
pokazuje tybetańskie sylaby pojedynczo. Obie strony są po polsku.

Sześć prostych stron bez JavaScriptu pokazuje po jednej wersji tekstu. Prowadzą do nich linki „Same teksty”
na stronie `sutra-serca/`:

- `sutra-serca/sanskryt/`
- `sutra-serca/transliteracja-z-sanskrytu/`
- `sutra-serca/tybetanski/`
- `sutra-serca/transliteracja-z-tybetanskiego/`
- `sutra-serca/tlumaczenie-blizsze-sanskrytowi/`
- `sutra-serca/tlumaczenie-benchen/`

Podział na zwrotki i ich numery są jak w tabeli `sanskrit_text_segments`. Strony tybetańskie i Benchen mają
12 zwrotek, sanskryckie 9, bo krótka recenzja nie ma zwrotek 2, 10 i 12. Każda zwrotka ma kotwicę `#zwrotka-N`.
Tekst jest wpisany w HTML, więc po zmianie w SQL popraw też stronę. Źródłem prawdy zostaje SQL.

Strona główna Sutry i sznurek działają inaczej:

- Treść czytają z `GET /api/teksty-sanskryckie/sutra-serca`; kod w `piosenki/teksty_sanskryckie.py`.
- Dane są w tabelach `sanskrit_*` i `tibetan_*`, poza wspólną warstwą `content_*`. Content Explorer ich nie pokazuje.
- Obrazki pasków leżą w `sutra-serca/assets/`, a ich ścieżki w tabeli `sanskrit_segment_assets`.
  Obok jest czcionka Noto Serif Tibetan dla strony `tybetanski/`, z licencją OFL.
- Grafika sznurka jest w całości w `sutra-serca/sznurek/index.html`, bez osobnych plików; opis budowy: `sutra-serca/README.md`.
- Pochodzenie kopii i źródła: `sutra-serca/README.md`.
- Wejście ze strony głównej: wpis pod „AI wybucha, pęka czy pełga?”, po polsku i po angielsku.

---

# 10. Najkrótsza mapa katalogów

```text
/
├── index.html / index-en.html     publiczna brama
├── cv/                            profil zawodowy, statyczny
├── rownania/                      matematyka/fizyka/AI, statyczny
├── rosja/                         treść + anchory + content_* SQL
├── audhd/                         treść + anchory + content_* SQL
├── piosenki/                      publiczny dział + backend Flask + SQL + viewer playlist
├── niebo/                         „Niebo z tekstów”: mapa 3D sekcji z kolekcji teksty + piosenki
├── sutra-serca/                   Sutra Serca: strona, sznurek, 6 prostych stron, migracje; dane w SQL
├── rag/                           RAG na dwa sposoby; podstrony `rag/pytania/` i `rag/podobne-piosenki/`
├── techniczne/                    publiczne viewery wspólnej infrastruktury
├── bledy-AI/                      rejestr błędów AI
└── .github/workflows/             automatyzacja
```

Najważniejszy wyjątek od intuicji katalogowej:

**kod wspólnej bazy treści (`rosja`, `audhd`, `teksty`, `piosenki`) i backend API mieszka w `piosenki/`, ponieważ właśnie ten katalog jest rootem usługi Render. Nie oznacza to, że dane `content_*` są „danymi piosenek”.**

---

# Aktualizacja 2026-09-11 — playlisty w projekcie `piosenki`

Aktualna warstwa playlist jest zdefiniowana w `piosenki/schema.sql` i obejmuje:

- `playlist`;
- `playlist_item`;
- `playlist_tag_def`;
- `external_track`;
- `external_track_utwu`.

Historia migracji znajduje się w `piosenki/migrations/`. Najważniejsze kroki obejmują metadane playlist, normalizację `external_track`, most `external_track_utwu`, dodanie `external_track_pk` do `playlist_item`, identyfikator Spotify dla `AllTimeBestSpotify` i tag właściciela obecnych playlist.

Robocze eksporty playlist pozostają w `dane-robocze/`, m.in. `dane-robocze/playlistyspotifybestof/`. Plik audytowy nierozwiązanych pozycji znajduje się w `dane-robocze/csv-tsv/SOL_playlisty-brak-utwu-id-95.csv`.

Po imporcie bieżący stan playlist należy odczytywać z Turso/SQL, a nie rekonstruować z XLSX/CSV.

Pełne szczegóły i zasady dla kolejnych czatów są w `SOL_DOKUMENTACJA-PLAYLISTY-AKTUALNA.md`.
