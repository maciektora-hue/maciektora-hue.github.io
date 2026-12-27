# RAG na dwa sposoby

Wersja: 01.05 · Data: 2026-12-27

Wektory kontra tagi: różne podejścia do przeszukiwania i analizy prozy oraz słów piosenek.

- Strona: [po polsku](https://maciektora-hue.github.io/rag/) · [po angielsku](https://maciektora-hue.github.io/rag/index-en.html)
- Pliki: `index.html`, `index-en.html`

## W skrócie

| | Proza: teksty o Rosji | Słowa piosenek |
|---|---|---|
| Zbiór | 16 tekstów, 1186 kawałków po sekcjach | 939 tekstów |
| Sposób szukania | wektory, tabela `content_chunks` | tagi, tabele `tag_snapshots` i `tag_catalog`; wektory, tabela `lyrics_chunks` |
| Test | 7 z 9 cytatów w pierwszej piątce; tagi, tytuły i streszczenia: 3 z 9 | jeszcze nie było |
| Wektory | są | są od 2026-12-27; pytaj po polsku i po angielsku |

RAG to wyszukanie i odpowiedź na jego podstawie. Wektory są jednym ze sposobów szukania, a nie
warunkiem. Statystyki i wykresy tagów RAG-iem nie są, bo żaden model nie pisze tam odpowiedzi.

Dostęp: rozmowa z Claude, który ma dostęp do bazy (aplikacja na telefon, claude.ai, aplikacja na komputer).
Strona WWW nie ma API do zadawania pytań.

## Źródła

- Test na prozie: [pytania](../techniczne/rag/PYTANIA_TESTOWE.md), [wyniki i czasy](../techniczne/rag/CZASY_KROKOW.md), [pytanie po pytaniu](../techniczne/rag/WYNIKI_PYTAN.md)
- Podobne piosenki, wersje i covery: [zapytania i wyniki](../techniczne/rag/PODOBNE_PIOSENKI.md)
- Podział długich piosenek: [analiza i reguły](../techniczne/rag/PIOSENKI_PODZIAL.md), [`chunki_piosenek.py`](../techniczne/rag/chunki_piosenek.py), [`wektory_piosenek.py`](../techniczne/rag/wektory_piosenek.py)
- Skrypty: [`chunki.py`](../techniczne/rag/chunki.py), [`test_rag.py`](../techniczne/rag/test_rag.py)
- Tagi: [dokumentacja słów i tagów](../SOL_DOKUMENTACJA-SLOWA-LYRICS-TAGI-AKTUALNA.md)

Analizy podobieństwa robimy na 890 tekstach ze słowami; 49 streszczeń pomijamy, bo są podobne do siebie stylem.

Liczby o piosenkach pochodzą z bazy SQL, stan na 2026-12-27.
