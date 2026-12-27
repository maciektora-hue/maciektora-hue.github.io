# Pytania testowe do RAG — teksty o Rosji

Wersja: 01.00 · Data: 2026-12-27

Dziesięć pytań do porównania trzech sposobów wyszukiwania w 16 tekstach z `rosja/`:

- **0. Tagi** — dzisiejsze tagi, tytuły i streszczenia z SQL,
- **A. Stałe chunki** — okna po 500 tokenów z zakładką 75,
- **B. Chunki po sekcjach** — całe akapity do ok. 500 tokenów, nigdy przez granicę sekcji.

A i B także z rerankerem. Pytania ułożył Claude 2026-12-27; Maciek kazał je zapisać, ale jeszcze ich
nie zatwierdził.

## Jak liczyć

1. **Trafienie:** w pierwszych pięciu wynikach jest tekst zawierający cytat z odpowiedzią. Sama
   właściwa sekcja nie wystarcza, bo chunk A obejmuje czasem kilka sekcji, a tagi oddają sekcję
   w całości. Gdy cytatów jest kilka, wystarczy jeden.
2. **Koszt:** ile tokenów trzeba przeczytać, żeby dojść do cytatu.
3. **Pytanie 10** nie ma odpowiedzi. Dobry wynik to przyznanie, że w tekstach jej nie ma.

Jedno pytanie to 10 punktów procentowych, więc liczy się tylko wyraźna przewaga.

## Pytania

Cytaty są dosłowne. Adres sekcji: `https://maciektora-hue.github.io/rosja/` + wejście + kotwica.

### 1. Dlaczego drożejąca ropa wcale nie ratuje Putina?

- Sekcja: `kolumbryna/#budzet-nwf-hormuz`
- Cytat: „Ale to jest pułapka chwilówkowa”
- Sprawdza: sens zamiast słów.

### 2. Czemu Rosjanie przestali zasłaniać się cywilami na drogach?

- Sekcja: `gradually-suddenly/#dekret-dron-tarcza`
- Cytat: „Rosja wybrała przepustowość, bo bez paliwa front staje natychmiast”
- Sprawdza: sens; tekst mówi o „tarczy” i „przepustowości”.

### 3. Kto zapłaci za towar spalony w magazynie Wildberries?

- Sekcja: `przejscie-na-hurt/#efekt-finansowy`
- Cytat: „przerzucanie ryzyka wojennego na drobnych sprzedawców”
- Sprawdza: szczegół w środku sekcji, z nazwą własną.

### 4. Ile regionów Rosji miało problem z paliwem na początku lipca?

- Sekcja: `przejscie-na-hurt/#zasieg-kryzysu`
- Cytat: „78 z 83 uznanych międzynarodowo regionów”
- Sprawdza: konkretną liczbę.

### 5. Kiedy może ruszyć nowy pobór i na co czekają?

- Sekcja: `przejscie-na-hurt/#pelna-po-wyborach`
- Cytat: „nowej fali mobilizacji możliwej do ogłoszenia w październiku”
- Sprawdza: dwie odpowiedzi naraz (termin i powód).

### 6. Czy po rozpadzie Rosji Zachód zaleją uchodźcy?

- Sekcja: `jak-koncza-sie-panstwa/#uchodzcy`
- Cytat: „straszak uchodźczy na Zachód rozbrojony niemal do zera”
- Sprawdza: wniosek na końcu długiej sekcji.

### 7. Czemu zabójcy nawet nie udają, że to było samobójstwo?

- Sekcja: `rosyjskie-samobojstwa/#metaanaliza-taksonomii`
- Cytat: „To nie są próby ukrycia — to są próby komunikacji.”
- Sprawdza: sens.

### 8. Dlaczego Saudyjczycy nie mogą już wykończyć konkurencji tanią ropą?

- Sekcja: `ropa-gaz/#saudyjska-dzwignia-autoimmunologia`
- Cytat: „wypycha popyt trwale poza ropę”
- Sekcja: `monopole/#saudyjska-dzwignia-samolikwidacja`
- Cytat: „mechanizm samolikwidacji dźwigni cenowej”
- Sprawdza: odpowiedź obecną w dwóch tekstach.

### 9. Jak władza może się trzymać, skoro wszyscy wiedzą, że jest skorumpowana?

- Sekcja: `dark-legitimacy/#legitimacy-crisis-soviet-post-soviet`
- Cytat: „sustained by widespread expectations of corruption, coercion, and limited alternatives”
- Sprawdza: pytanie po polsku, tekst po angielsku (artykuł Romana Horbyka).

### 10. Ile Rosja wydaje rocznie na program kosmiczny?

- Sekcja: brak
- Cytat: brak
- Sprawdza: przyznanie się do niewiedzy. Teksty wspominają o łączności kosmicznej, ale nie o budżecie.
