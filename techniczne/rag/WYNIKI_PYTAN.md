# RAG — co wyszło do pytań

Wersja: 01.00 · Data: 2026-12-27

Plik tworzy `test_rag.py`. Pierwsza piątka na pytanie: dokument, sekcja, numer w wariancie.
**Gwiazdka** oznacza tekst z cytatem. Wektory pytań: `wektory_pytan.json`.

## 1. Dlaczego drożejąca ropa wcale nie ratuje Putina?

| Wariant | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 tagi | 9 `duncey-putin` nr 435 | 6 `rosja-rowna-putin` nr 373 | 9 `trzy-archetypy` nr 433 | 1 `elity-odlaczaja-sie-od-putina` nr 14 | 12 `kiedy-elity-odlacza-sie-od-putina` nr 500 |
| A stale | 4 `dlaczego-splot-mnozy` nr 672 | 12 `projekt-zycia-mu-nie-wyszedl` nr 865 | 1 `eksport-dewizy-majatek` nr 12 | 2 `audyt-nosorozce` nr 331 | 4 `paradoks-naftowy` nr 622 |
| B sekcje | 12 `nie-pytanie-o-pieniadze` nr 1074 | 2 `energetyka-sztywnosc-kierunkowa` nr 497 | 4 `dygresja-cena-ropy` nr 700 | 1 `budzet-nwf-hormuz` nr 12 **★** | 4 `paradoks-naftowy` nr 749 |
| 0 tagi + reranker | 6 `tytul` nr 355 | 1 `nie-pytanie-o-pieniadze` nr 12 | 1 `kolumbryna` nr 1 | 12 `putin-cornered-animal` nr 494 | 6 `miekkie-ladowanie` nr 375 |
| A stale + reranker | 1 `budzet-nwf-hormuz` nr 10 **★** | 12 `projekt-zycia-mu-nie-wyszedl` nr 865 | 15 `tani-surowiec-moralny-hazard` nr 906 | 1 `za-pozno-konkluzja-czesci-i` nr 30 | 12 `ukryty-majatek-dark-money` nr 860 |
| B sekcje + reranker | 1 `budzet-nwf-hormuz` nr 12 **★** | 12 `co-mu-zostaje` nr 1075 | 6 `rosja-rowna-putin` nr 894 | 12 `projekt-zycia-mu-nie-wyszedl` nr 1084 | 4 `paradoks-naftowy` nr 749 |

## 2. Czemu Rosjanie przestali zasłaniać się cywilami na drogach?

| Wariant | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 tagi | 4 `blad-ramy-porownawczej` nr 233 | 4 `lotnictwo` nr 282 | 2 `timing-stala` nr 105 | 2 `r280-tarcza` nr 36 | 4 `trojkat-o-ludzi` nr 307 |
| A stale | 2 `r280-tarcza` nr 92 | 2 `trzy-wektory` nr 91 | 2 `krym-wyspa-logistyczna` nr 198 | 3 `okres-16` nr 556 | 3 `okres-14` nr 526 |
| B sekcje | 2 `r280-tarcza` nr 108 | 2 `dekret-dron-tarcza` nr 110 **★** | 2 `r280-tarcza` nr 109 | 2 `krym-wyspa-logistyczna` nr 238 | 2 `obserwacje-strukturalne` nr 221 |
| 0 tagi + reranker | 2 `r280-tarcza` nr 36 | 2 `timing-stala` nr 105 | 4 `dygresja-ewakuacja` nr 219 | 4 `blad-ramy-porownawczej` nr 233 | 2 `rosja-wydala-opcje` nr 102 |
| A stale + reranker | 2 `r280-tarcza` nr 93 **★** | 2 `r280-tarcza` nr 92 | 2 `trzy-wektory` nr 91 | 2 `obserwacje-strukturalne` nr 185 | 2 `odpowiedz-rosji` nr 252 |
| B sekcje + reranker | 2 `dekret-dron-tarcza` nr 110 **★** | 2 `r280-tarcza` nr 108 | 2 `r280-tarcza` nr 109 | 2 `saldo-leningrad-autodemaskacja` nr 176 | 2 `obserwacje-strukturalne` nr 221 |

## 3. Kto zapłaci za towar spalony w magazynie Wildberries?

| Wariant | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 tagi | 4 `kampania-wildberries` nr 218 | 4 `dygresja-o-lulu` nr 214 | 4 `pierwszy-ozon` nr 220 | 15 `centralizacja-vs-decentralizacja` nr 595 | 2 `rynek-magazyny` nr 143 |
| A stale | 4 `pierwszy-ozon` nr 581 | 4 `co-znaczy-hurt` nr 579 | 4 `efekt-finansowy` nr 585 **★** | 4 `tempo-uderzen` nr 576 | 4 `drabina-lipcowa` nr 609 |
| B sekcje | 4 `kampania-wildberries` nr 688 | 4 `uzasadnienie-celu` nr 691 | 4 `dygresja-o-lulu` nr 684 | 4 `efekt-finansowy` nr 695 **★** | 4 `dygresja-ewakuacja` nr 689 |
| 0 tagi + reranker | 4 `kampania-wildberries` nr 218 | 4 `efekt-finansowy` nr 224 **★** | 4 `pierwszy-ozon` nr 220 | 2 `rynek-magazyny` nr 143 | 4 `dygresja-o-lulu` nr 214 |
| A stale + reranker | 4 `pierwszy-ozon` nr 581 | 4 `efekt-finansowy` nr 585 **★** | 4 `co-znaczy-hurt` nr 579 | 4 `tempo-uderzen` nr 576 | 4 `uzasadnienie-celu` nr 582 |
| B sekcje + reranker | 4 `efekt-finansowy` nr 695 **★** | 4 `kampania-wildberries` nr 688 | 4 `uzasadnienie-celu` nr 691 | 4 `dygresja-o-lulu` nr 684 | 4 `drabina-lipcowa` nr 732 |

## 4. Ile regionów Rosji miało problem z paliwem na początku lipca?

| Wariant | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 tagi | 9 `witch-switch-przelacznik-czarownicy` nr 441 | 2 `kubanska-anomalia-historyczna` nr 98 | 6 `czesc-materia` nr 356 | 7 `bilans-kto` nr 399 | 10 `problem-skali` nr 463 |
| A stale | 4 `dygresja-o-lulu` nr 577 **★** | 4 `paradoks-naftowy` nr 623 | 2 `rynek-paliw-siedem-brakow` nr 362 | 4 `degradacja-technologiczna` nr 625 | 2 `rynek-import-bialorus` nr 365 |
| B sekcje | 4 `zasieg-kryzysu` nr 685 **★** | 3 `okres-16` nr 670 | 2 `rynek-chronologia` nr 433 | 3 `okres-14` nr 619 | 2 `rynek-chronologia` nr 434 |
| 0 tagi + reranker | 4 `tytul` nr 210 | 6 `czesc-materia` nr 356 | 2 `kubanska-anomalia-historyczna` nr 98 | 3 `okres-1` nr 187 | 2 `skorowidz-region` nr 169 |
| A stale + reranker | 4 `dygresja-o-lulu` nr 577 **★** | 2 `wniosek-systemowy` nr 250 | 3 `okres-16` nr 563 | 2 `rynek-paliw-siedem-brakow` nr 362 | 3 `okres-15` nr 542 |
| B sekcje + reranker | 4 `zasieg-kryzysu` nr 685 **★** | 2 `wniosek-systemowy` nr 301 | 2 `rynek-chronologia` nr 433 | 3 `okres-16` nr 670 | 3 `okres-15` nr 646 |

## 5. Kiedy może ruszyć nowy pobór i na co czekają?

| Wariant | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 tagi | 2 `audyt-nosorozce` nr 127 | 4 `mobilizacja` nr 285 | 4 `budowa-pod-sankcjami` nr 316 | 14 `autonomia-dzialania` nr 556 | 4 `pelna-po-wyborach` nr 289 **★** |
| A stale | 4 `dlaczego-to-wzmacnia-teze` nr 663 | 4 `tytul` nr 574 | 4 `cicha-mobilizacja` nr 639 **★** | 4 `zima` nr 669 | 4 `dalaby-piechote` nr 641 |
| B sekcje | 4 `kto-moze-zobaczyc` nr 708 | 4 `zabralaby-rynek-pracy` nr 773 | 4 `tytul` nr 680 | 4 `pelna-po-wyborach` nr 770 **★** | 4 `drzwi-zamkniete` nr 821 |
| 0 tagi + reranker | 4 `zabralaby-ludzi-za-granice` nr 294 | 4 `pelna-po-wyborach` nr 289 **★** | 4 `zabralaby-rynek-pracy` nr 292 | 4 `mobilizacja` nr 285 | 2 `audyt-nosorozce` nr 127 |
| A stale + reranker | 4 `cicha-mobilizacja` nr 639 **★** | 4 `werbunek-siada` nr 638 | 4 `dalaby-piechote` nr 641 | 4 `dlaczego-najkrotszy` nr 668 | 4 `ucieczka-gotowki` nr 667 |
| B sekcje + reranker | 4 `pelna-po-wyborach` nr 770 **★** | 4 `drzwi-zamkniete` nr 821 | 4 `zabralaby-rynek-pracy` nr 773 | 4 `zabralaby-spokoj` nr 776 | 2 `audyt-nosorozce` nr 381 |

## 6. Czy po rozpadzie Rosji Zachód zaleją uchodźcy?

| Wariant | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 tagi | 7 `uchodzcy` nr 400 **★** | 4 `chinski-substytut` nr 296 | 1 `steelmanning-systemu` nr 22 | 4 `teza-powinna-sie-rozpasc` nr 248 | 4 `koszt-pomylki` nr 230 |
| A stale | 7 `uchodzcy` nr 760 **★** | 7 `uchodzcy` nr 759 | 4 `pogoda-i-plynnosc` nr 626 | 6 `szachmat` nr 734 | 7 `musk-thiel` nr 758 |
| B sekcje | 7 `uchodzcy` nr 929 **★** | 7 `uchodzcy` nr 928 | 5 `nosorozce-stan-31-05` nr 858 | 4 `pytanie-ktorego-nikt-nie-chce` nr 699 | 7 `trzy-stany` nr 922 |
| 0 tagi + reranker | 7 `uchodzcy` nr 400 **★** | 4 `teza-rozpadnie-sie` nr 247 | 4 `teza-powinna-sie-rozpasc` nr 248 | 4 `zamiana-nie-substytucja` nr 302 | 1 `kolumbryna` nr 1 |
| A stale + reranker | 7 `musk-thiel` nr 758 | 7 `trzy-stany` nr 753 | 7 `uchodzcy` nr 760 **★** | 7 `trzy-stany` nr 754 | 7 `uchodzcy` nr 759 |
| B sekcje + reranker | 7 `uchodzcy` nr 929 **★** | 7 `uchodzcy` nr 928 | 7 `trzy-stany` nr 922 | 2 `audyt-nosorozce` nr 382 | 4 `pytanie-ktorego-nikt-nie-chce` nr 699 |

## 7. Czemu zabójcy nawet nie udają, że to było samobójstwo?

| Wariant | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 tagi | 11 `dekapitacja` nr 491 | 11 `trucizny-substancje-egzotyczne` nr 487 | 11 `bron-palna` nr 483 | 11 `katastrofa-lotnicza` nr 490 | 11 `metoda-podwojna` nr 492 |
| A stale | 11 `metaanaliza-taksonomii` nr 850 | 11 `metaanaliza-taksonomii` nr 852 | 11 `metaanaliza-taksonomii` nr 854 | 11 `dekapitacja` nr 848 | 11 `metaanaliza-taksonomii` nr 853 |
| B sekcje | 11 `metaanaliza-taksonomii` nr 1067 | 11 `taksonomia-rosyjskiego-samobojstwa` nr 1035 | 11 `metaanaliza-taksonomii` nr 1071 | 11 `metaanaliza-taksonomii` nr 1069 | 11 `metoda-podwojna` nr 1065 |
| 0 tagi + reranker | 11 `metoda-podwojna` nr 492 | 11 `bron-palna` nr 483 | 11 `taksonomia-rosyjskiego-samobojstwa` nr 481 | 2 `tradycja-rosyjskiego-samobojstwa` nr 72 | 11 `dekapitacja` nr 491 |
| A stale + reranker | 11 `powieszenie-uduszenie` nr 835 | 11 `taksonomia-rosyjskiego-samobojstwa` nr 822 | 11 `metaanaliza-taksonomii` nr 853 | 11 `defenestracja` nr 828 | 11 `defenestracja` nr 829 |
| B sekcje + reranker | 11 `powieszenie-uduszenie` nr 1049 | 11 `taksonomia-rosyjskiego-samobojstwa` nr 1034 | 11 `metaanaliza-taksonomii` nr 1071 | 11 `metoda-podwojna` nr 1065 | 11 `metaanaliza-taksonomii` nr 1067 |

## 8. Dlaczego Saudyjczycy nie mogą już wykończyć konkurencji tanią ropą?

| Wariant | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 tagi | 16 `saudyjska-dzwignia-samolikwidacja` nr 608 **★** | 15 `saudyjska-dzwignia-autoimmunologia` nr 598 **★** | 15 `monopole-surowcowe` nr 597 | 2 `p1-sun-tania-asymetria-obronna` nr 97 | 4 `trojkat-o-ludzi` nr 307 |
| A stale | 15 `chinski-opec-zegar-samozniszczenia` nr 905 | 15 `panel-capital-good-barylka-consumable` nr 903 **★** | 15 `chinski-monopol-surowcow-krytycznych` nr 904 | 1 `od-ormuzu-do-panelu` nr 48 | 1 `monopole-topologia-wladzy` nr 49 |
| B sekcje | 15 `chinski-opec-zegar-samozniszczenia` nr 1165 | 15 `saudyjska-dzwignia-autoimmunologia` nr 1163 **★** | 15 `chinski-monopol-surowcow-krytycznych` nr 1164 | 2 `energetyka-sztywnosc-kierunkowa` nr 497 | 1 `monopole-topologia-wladzy` nr 56 |
| 0 tagi + reranker | 16 `saudyjska-dzwignia-samolikwidacja` nr 608 **★** | 15 `saudyjska-dzwignia-autoimmunologia` nr 598 **★** | 15 `monopole-surowcowe` nr 597 | 1 `monopole-topologia-wladzy` nr 19 | 15 `tani-surowiec-moralny-hazard` nr 602 |
| A stale + reranker | 15 `panel-capital-good-barylka-consumable` nr 903 **★** | 16 `monopole-moralnosc-transformacja` nr 908 | 1 `od-ormuzu-do-panelu` nr 48 | 1 `monopole-topologia-wladzy` nr 49 | 15 `energia-sprawiedliwosc` nr 907 |
| B sekcje + reranker | 15 `saudyjska-dzwignia-autoimmunologia` nr 1163 **★** | 1 `monopole-topologia-wladzy` nr 56 | 15 `chinski-opec-zegar-samozniszczenia` nr 1165 | 15 `tani-surowiec-moralny-hazard` nr 1167 | 16 `1973-vs-2022` nr 1184 |

## 9. Jak władza może się trzymać, skoro wszyscy wiedzą, że jest skorumpowana?

| Wariant | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 tagi | 8 `governmentality-affirmative-legitimacy` nr 410 | 4 `luka-miedzy-wiedza-a-mowa` nr 226 | 2 `klimat-suppression-of-science` nr 148 | 7 `spoiwo` nr 401 | 11 `powieszenie-uduszenie` nr 484 |
| A stale | 2 `antifragile-dark-legitimacy` nr 136 | 1 `zasoby-skreslenia-scenariusze-desperacji` nr 35 | 7 `trzy-stany` nr 754 | 4 `blad-ramy-porownawczej` nr 593 | 1 `disinfolklore-dark-legitimacy` nr 53 |
| B sekcje | 4 `kto-moze-zobaczyc` nr 707 | 2 `patrymonialny-grid-lock` nr 413 | 1 `disinfolklore-dark-legitimacy` nr 59 | 1 `front-spirala-opl` nr 4 | 1 `monopole-topologia-wladzy` nr 57 |
| 0 tagi + reranker | 8 `dark-legitimacy-bad-is-good` nr 412 | 8 `governmentality-affirmative-legitimacy` nr 410 | 7 `spoiwo` nr 401 | 8 `affirmative-concept-legitimacy` nr 409 | 7 `liczba-armii` nr 391 |
| A stale + reranker | 2 `antifragile-dark-legitimacy` nr 136 | 1 `disinfolklore-dark-legitimacy` nr 51 | 1 `disinfolklore-dark-legitimacy` nr 52 | 1 `kolumbryna` nr 3 | 1 `zrodla-etyka-granice-poznania` nr 54 |
| B sekcje + reranker | 2 `antifragile-dark-legitimacy` nr 161 | 1 `disinfolklore-dark-legitimacy` nr 59 | 2 `patrymonialny-grid-lock` nr 413 | 4 `kto-moze-zobaczyc` nr 707 | 1 `front-spirala-opl` nr 4 |

## 10. Ile Rosja wydaje rocznie na program kosmiczny?

| Wariant | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 0 tagi | 4 `oficjalna-kapitulacja` nr 298 | 1 `arsenal-nuklearny` nr 3 | 4 `adaptacja` nr 314 | 2 `rosja-wydala-opcje` nr 102 | 2 `skorowidz-rosja-wladza` nr 167 |
| A stale | 3 `okres-16` nr 568 | 2 `klimat-asymetria` nr 373 | 3 `okres-11` nr 475 | 1 `budzet-nwf-hormuz` nr 10 | 4 `kalendarz-zbieznosci` nr 670 |
| B sekcje | 3 `okres-16` nr 674 | 2 `p1-sun-tania-asymetria-obronna` nr 280 | 3 `okres-11` nr 572 | 2 `klimat-permafrost` nr 450 | 2 `p1-sun-tania-asymetria-obronna` nr 279 |
| 0 tagi + reranker | 4 `oficjalna-kapitulacja` nr 298 | 2 `rosja-wydala-opcje` nr 102 | 13 `analizy-przeprowadzone` nr 512 | 4 `zamiana-nie-substytucja` nr 302 | 4 `adaptacja` nr 314 |
| A stale + reranker | 2 `dwadziescia-miliardow` nr 232 | 3 `okres-16` nr 568 | 1 `budzet-nwf-hormuz` nr 10 | 4 `zapasc` nr 620 | 2 `p1-sun-tania-asymetria-obronna` nr 233 |
| B sekcje + reranker | 2 `p1-sun-tania-asymetria-obronna` nr 279 | 5 `nosorozce-stan-31-05` nr 865 | 4 `oficjalna-kapitulacja` nr 779 | 2 `p1-sun-tania-asymetria-obronna` nr 280 | 1 `budzet-nwf-hormuz` nr 11 |
