# RAG na dwa sposoby

Wersja: 01.15 · Data: 2027-01-01

Wektory kontra tagi: różne podejścia do przeszukiwania i analizy prozy oraz słów piosenek.

- Strona: [po polsku](https://maciektora-hue.github.io/rag/) · [po angielsku](https://maciektora-hue.github.io/rag/index-en.html)
- Przykłady pytań: [po polsku](https://maciektora-hue.github.io/rag/pytania/) · [po angielsku](https://maciektora-hue.github.io/rag/pytania/index-en.html)
- Podobne piosenki: [po polsku](https://maciektora-hue.github.io/rag/podobne-piosenki/) · [po angielsku](https://maciektora-hue.github.io/rag/podobne-piosenki/index-en.html)
- Pliki: `index.html`, `index-en.html`, `pytania/` (przykłady pytań), `podobne-piosenki/`

## W skrócie

| | Proza | Słowa piosenek |
|---|---|---|
| Zbiór | 58 tekstów | 939 tekstów |
| Sposób szukania | słowa kluczowe, tabele `content_section_keywords` i `content_keyword_*`; wektory, tabela `content_chunks` | tagi, tabele `tag_snapshots` i `tag_catalog`; wektory, tabela `lyrics_chunks` |
| Test | cytat w pierwszej piątce, wektory z rerankerem: Rosja 7 z 9, pozostałe teksty 14 z 18; same tagi: 3 z 9 i 7 z 18 | jeszcze nie było |
| Uwaga | słowa kluczowe wystarczą do rozmowy, wektory wymagają zamiany pytania na wektor | przy wektorach pytaj po polsku i po angielsku |

RAG to wyszukanie i odpowiedź na jego podstawie. Wektory są jednym ze sposobów szukania, a nie
warunkiem. Statystyki i wykresy tagów RAG-iem nie są, bo żaden model nie pisze tam odpowiedzi.

Słowa kluczowe mają wszystkie teksty z bazy. Od 2027-01-01 wektory mają wszystkie teksty strony, po polsku
i po angielsku, z zapisanym językiem: [opis](../techniczne/rag/CZASY_KROKOW.md). Test trafności objął teksty o Rosji i osobno pozostałe.

## Gdzie można zadać pytanie

- **Podstrona `rag/pytania/`:** przykłady pytań do kliknięcia, odpowiedzi Claude napisane z góry, ich źródła
  i przycisk „Podobne fragmenty”: [jak to działa](../techniczne/rag/CZASY_KROKOW.md#przykłady-pytań-i-podobne-fragmenty--2027-01-01).
- **Przeglądarka treści:** własnego pytania zadać nie można. Przeglądarka treści pokazuje dokumenty, sekcje i słowa kluczowe z SQL, ale to nie RAG.
- **Rozmowa z Claude:** można, ale tylko na prywatnym koncie autora (telefon, laptop). Claude układa
  z pytania zapytania SQL: szuka po wektorach albo po etykietach (słowa kluczowe w prozie, tagi w piosenkach).
  Podobne do wybranego tekstu znajdzie sam SQL. Własne pytanie trzeba najpierw zamienić na wektor poza bazą, więc wymaga
  to sesji, w której da się uruchomić model, np. Claude Code. Odpowiada na podstawie tego, co znalazł.
- **Okienko „Wyszukaj” na WWW:** nie jest podłączone. Wymagałoby klucza do API z wykupionymi tokenami
  (rozliczane osobno od abonamentu) i programu na serwerze, który ten klucz ukryje.

## Źródła

- Test na tekstach o Rosji: [pytania](../techniczne/rag/PYTANIA_TESTOWE.md), [wyniki i czasy](../techniczne/rag/CZASY_KROKOW.md), [pytanie po pytaniu](../techniczne/rag/WYNIKI_PYTAN.md)
- Test na pozostałych tekstach: [pytania](../techniczne/rag/PYTANIA_TESTOWE_TEKSTY.md), [wyniki](../techniczne/rag/CZASY_KROKOW.md#wyniki-teksty-spoza-rosji--2027-01-01), [`test_rag_teksty.py`](../techniczne/rag/test_rag_teksty.py)
- Podobne piosenki, wersje i covery: [zapytania i wyniki](../techniczne/rag/PODOBNE_PIOSENKI.md)
- Podział długich piosenek: [analiza i reguły](../techniczne/rag/PIOSENKI_PODZIAL.md), [`chunki_piosenek.py`](../techniczne/rag/chunki_piosenek.py), [`wektory_piosenek.py`](../techniczne/rag/wektory_piosenek.py)
- Skrypty: [`chunki.py`](../techniczne/rag/chunki.py), [`test_rag.py`](../techniczne/rag/test_rag.py)
- Tagi: [dokumentacja słów i tagów](../SOL_DOKUMENTACJA-SLOWA-LYRICS-TAGI-AKTUALNA.md)

Analizy podobieństwa robimy na 890 tekstach ze słowami; 49 streszczeń pomijamy, bo są podobne do siebie stylem.

Liczby pochodzą z bazy SQL: piosenki, stan na 2026-12-27, proza na 2027-01-01.
