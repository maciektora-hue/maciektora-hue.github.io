# Instrukcja dla wszystkich agentów

Wersja: 02.01 · Data: 2026-12-19

Jeden plik dla Claude, SOL (ChatGPT, Codex) i każdego kolejnego modelu. `CLAUDE.md` tylko go
importuje, bo Claude Code czyta `CLAUDE.md`, a Codex `AGENTS.md`. Zastępuje
`INSTRUKCJA-DLA-AGENTOW.md`, `ZASADA-TYLKO-SQL.md` (i `.txt`) oraz
`ZASADA-BEZ-DODATKOWYCH-SPRAWDZEN.md` — te pliki zostają pod starymi adresami jako odsyłacze,
bo stały jest adres. Zmiany instrukcji wpisuj wyłącznie tutaj.

Repozytorium: `maciektora-hue/maciektora-hue.github.io`. Baza: Supabase `maciekGithubHue`.

---

## 0. Na starcie

Ten plik wystarcza na start. Resztę czytaj, gdy zadanie jej dotyczy:

| gdy zadanie dotyczy… | przeczytaj |
|---|---|
| sprzeczności źródeł, usług, Rendera, Supabase, Actions | `SOT-SOA-AKTUALNA.md` — rozstrzyga przy sprzeczności |
| nowego adresu, pliku HTML, katalogu | `SOL_DOKUMENTACJA-KATALOGI-AKTUALNA.md`, sekcja 0.1 |
| nowego wydania, stubu, wejścia WWW | `SOL_DOKUMENTACJA-STUBY-AKTUALNA.md` |
| piosenek, playlist, audio, tekstów | odpowiednią `SOL_DOKUMENTACJA-*-AKTUALNA.md` |
| zadań do zrobienia | `zadania/` |
| błędu AI | `bledy-AI/` |

**Stan faktyczny bije pamięć.** Ścieżki zapamiętane z poprzednich rozmów bywają nieaktualne
— między sesjami zmieniło się ich kilkadziesiąt. Sprawdź, zanim zapiszesz.

---

## 1. Dane — tylko SQL

Jedynym źródłem danych jest **SQL** — Supabase, projekt `maciekGithubHue`. XLS, XLSX, CSV, TSV
i pliki `.py` obok bazy są wejściem albo wyjściem, **nigdy odpowiedzią**. Bez wyraźnej zgody
użytkownika w konkretnym poleceniu nie otwieraj ich, nie czytaj, nie porównuj i nie uzupełniaj
nimi braków w SQL. Ta zasada ma pierwszeństwo przed starym workflow, dokumentacją i skryptami.

Drugi projekt na koncie, `hue-nexus-sql`, **nie jest nasz** — należy do repozytorium
`hue-nexus/happy-hue-ledger`. Nie przenoś danych między nimi bez wyraźnego polecenia.

---

## 2. Zakres

**Rób to, o co poproszono. Nic więcej.** Żadnych wyszukiwań, audytów, walidacji ani
porządkowania sąsiednich plików „na wszelki wypadek”. Problem poza zakresem **zgłoś, nie
naprawiaj**.

---

## 3. Sprzeczność = pytanie, nie wybór

Gdy polecenie przeczy wcześniej zapisanej zasadzie tego samego człowieka — **zapytaj, które
obowiązuje.** Nie wybieraj, nie wykonuj tego, co brzmi świeżej, nie dorabiaj uzasadnienia.
Zauważenie sprzeczności i wykonanie mimo to jest gorsze niż przeoczenie. Dotyczy wyłącznie
przypadku, gdy dwa zdania nie mogą być prawdziwe naraz, a nie dopytywania przy każdym poleceniu.

---

## 4. Adresy — stały jest ADRES, nie nazwa pliku

- adres publiczny to **katalog bez wersji**, np. `audhd/psychodynamika-cbt/`;
- nazwa pliku jest **wewnętrzna** — może mieć wersję, datę, autora, `NIE-PUBLIKOWAC`;
- **na zewnątrz idzie tylko adres**;
- przy nowym wydaniu **przepnij stub** według dokumentacji stubów.

Odwrotne brzmienie („nazwy plików zostają stałe”) kosztowało 19 przemianowanych plików
i 45 wyjątków w CI: `bledy-AI/MACIEK/` wpis 01, `bledy-AI/CLAUDE/` wpis 06.

---

## 5. Wersje dokumentów

`Wersja: XX.YY · Data: yyyy-mm-dd` w nagłówku dokumentu. Korekta podnosi `YY`, przebudowa
`XX`, **przy każdej zmianie treści**. Wiążący jest jawny zapis z dwukropkiem; numer w `<title>`
to ozdobnik i bywa nieodświeżony.

---

## 6. Deklaracja o własnej pracy to pomiar

„Przeczytałem”, „sprawdziłem” to liczby, nie wrażenia. Bez pomiaru odpowiedź brzmi
**„nie wiem, ile przeczytałem”**. Przykład: `bledy-AI/CLAUDE/` wpis 01 — „w całości” przy 20,4%.

---

## 7. Przed zapisem

- [ ] `python3 .github/scripts/check_stable_www.py` — zielone;
- [ ] obejrzyj listę plików w commicie, zwłaszcza po `git add -A`;
- [ ] wersja podniesiona, jeśli zmieniła się treść;
- [ ] stub przepięty, jeśli powstało nowe wydanie;
- [ ] nic poza zakresem.

Zielone CI znaczy tylko, że reguły strażnika nie zostały złamane, a nie że treść jest dobra.

---

## 8. Zadania jednorazowe

Workflow, skrypt albo import wykonany raz **ma się sam wyłączyć albo zostać usunięty**. Dwa
razy tak nie było: jedno zadanie-zombie odpalało się bez efektu przez 78 commitów.

---

## 9. Błędy AI

`bledy-AI/` — szuflady Claude, SOL i Maciek. Błąd, który kosztował czas albo wymagał cofania
zmian, **dopisz**: z liczbą, z cytatem polecenia w brzmieniu, w jakim padło, i z regułą, która
z niego wynika.

---

## 10. Sieć — Firecrawl tylko wtedy, gdy jest potrzebny

Do sieci sięgaj najpierw darmowymi drogami: wbudowanym wyszukiwaniem WWW, pobieraniem strony
pod adresem, `curl`/`wget`/Pythonem z kontenera, a stronę składaną w JavaScripcie wyrenderuj
Playwrightem. Firecrawla używaj dopiero, gdy te drogi zawiodą albo zadanie wymaga tego, co ma
tylko on: katalogu źródeł danych, wyszukiwarki prac naukowych, strony blokującej boty. Sięgając
po Firecrawla, napisz w jednym zdaniu dlaczego. Powód: Firecrawl płaci się kredytami z konta
użytkownika, a opisy jego umiejętności zachęcają do używania go odruchowo. Polecenie Maćka
z 2026-12-19: „żeby Firecrawl używać tylko wtedy, gdy jest rzeczywiście potrzebny”.
