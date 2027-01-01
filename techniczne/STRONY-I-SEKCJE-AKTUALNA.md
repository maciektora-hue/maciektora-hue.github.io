# Nowa strona, nowa sekcja, edycja strony

Wersja: 01.01 · Data: 2027-01-01

Tekst żyje w trzech miejscach: w HTML, w opisach w SQL i w wektorach. Żadne nie odświeża się samo
po zmianie pozostałych. Z bazy czytają Content Explorer, mapy 3D „Niebo” i przykłady pytań, więc
pominięty krok widać na stronie.

## Kolejność

Zmień HTML, otwórz Pull Request, a bazę zmieniaj dopiero po scaleniu. Powód: baza linkuje do kotwic
na opublikowanej stronie, a przed scaleniem prowadziłaby donikąd.

## Edycja istniejącej strony

1. Zmień wersję polską i angielską. Nagłówki i kotwice mają być w obu te same i w tej samej
   kolejności, bo po niej skrypt łączy angielskie sekcje z polskimi.
2. Podnieś wersję i datę w nagłówku obu stron.
3. Zostaw kotwice bez zmian, także gdy zmieniasz tytuł. Prowadzą do nich linki z innych stron i z bazy.
4. Uruchom `python3 .github/scripts/check_stable_www.py`.
5. Po scaleniu odśwież w bazie zmienione sekcje: opis po polsku i angielsku, słowa kluczowe, jeśli
   zmienił się temat, [długość](#długość-sekcji) i [wektory](#wektory).

Gdy usuwasz sekcję, usuń też jej wiersze z `content_section_keywords` i `content_section_metrics`,
a potem z `content_sections`. Wektory znikną razem z nią. Kolejne sekcje przenumeruj.

## Nowa sekcja

Zrób to samo co przy edycji, a ponadto:

1. Nadaj nagłówkowi kotwicę `id`, tę samą w obu językach.
2. Po scaleniu dodaj wiersz w `content_sections`:
   - `section_title` i `section_title_en`, `anchor`, `description` i `description_en`,
   - `heading_level`, `depth` i `parent_section_id`, czyli sekcję nadrzędną,
   - `section_order` i `structure_order`, zgodnie z kolejnością na stronie.
3. Dodaj od 1 do 5 słów kluczowych w `content_section_keywords`. Najpierw szukaj gotowych pojęć w
   `content_keyword_terms`, bo to wspólne pojęcia łączą teksty na mapach. Nowe pojęcie potrzebuje nazwy
   po polsku i po angielsku.

Numery `section_id`, `chunk_id` i pozostałe nie nadają się same: weź największy i dodaj 1.

## Nowa strona

1. Załóż katalog z `index.html` i `index-en.html`. Reguły adresów:
   [dokumentacja katalogów, sekcja 0.1](../SOL_DOKUMENTACJA-KATALOGI-AKTUALNA.md#01-konwencja-adresów-i-nazw-plików).
2. Daj jej tytuł, opis `description`, wersję z datą, przełącznik języka i link powrotny.
3. Podlinkuj ją ze strony nadrzędnej w obu językach.
4. Dopisz ją do [dokumentacji katalogów](../SOL_DOKUMENTACJA-KATALOGI-AKTUALNA.md).
5. Po scaleniu:
   - **Tekst do czytania:** dodaj wiersz w `content_documents`, a potem wszystkie sekcje i wektory jak wyżej.
   - **Narzędzie albo przeglądarka danych:** nie dodawaj do bazy. Dopisz ścieżkę do `POZA` w
     [`chunki_tekstow.py`](rag/chunki_tekstow.py), żeby skrypt nie liczył jej wektorów.

## Długość sekcji

`python3 techniczne/rag/miary_sekcji.py ŚCIEŻKA/index.html` podaje wartości do `content_section_metrics`.
Licz z polskiej strony.

## Wektory

Skrypt [`chunki_tekstow.py`](rag/chunki_tekstow.py) tnie teksty i liczy wektory, a dla tekstów o Rosji
robi to [`chunki.py`](rag/chunki.py). Najpierw popraw sekcje w SQL, bo skrypt porównuje z nimi kotwice.
W `content_chunks` podmień tylko wiersze zmienionych plików, według `source_file`. Obie wersje językowe
mają ten sam `section_id`, różnią się polem `lang`.

## Na koniec

- Otwórz opublikowaną stronę po polsku i po angielsku oraz jej wpis w
  [Content Explorerze](https://maciektora-hue.github.io/techniczne/content-explorer.html).
- Jeśli przybyło albo ubyło wierszy, popraw liczby w [`SOT-SOA-AKTUALNA.md`](../SOT-SOA-AKTUALNA.md)
  i [`CZASY_KROKOW.md`](rag/CZASY_KROKOW.md).
- Render wdrażaj tylko po zmianie w `piosenki/*.py`, ręcznie. Zwykła zmiana strony go nie wymaga.
