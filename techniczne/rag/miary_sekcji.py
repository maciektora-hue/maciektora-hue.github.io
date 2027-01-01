#!/usr/bin/env python3
"""Liczy dlugosc sekcji strony do tabeli content_section_metrics i podaje source_sha pliku.

Wersja: 01.00 · Data: 2027-01-01

Sekcja konczy sie na nastepnym naglowku tego samego albo wyzszego poziomu, wiec zawiera podsekcje.
Sam naglowek sekcji sie nie liczy. Kolumny: kotwica, char_count, letter_count, word_count.

    pip install lxml
    python miary_sekcji.py rag/index.html
"""
import re
import subprocess
import sys

from lxml import html as LH

plik = sys.argv[1]
s = open(plik, encoding="utf-8").read()
nag = [(m.start(), m.end(), int(m[1]), m[2])
       for m in re.finditer(r'<h([1-6])[^>]*\bid="([^"]+)"[^>]*>.*?</h\1>', s, re.S)]
koniec = next(i for i in (s.find("<footer"), s.find("</body"), len(s)) if i >= 0)
print("source_sha", subprocess.check_output(["git", "hash-object", plik], text=True).strip())
for i, (_, od, poziom, kotwica) in enumerate(nag):
    do = next((x[0] for x in nag[i + 1:] if x[2] <= poziom), koniec)
    t = re.sub(r"</?(a|b|i|code|strong|em|span|sup|sub)\b[^>]*>", "", s[od:do])
    t = LH.fromstring("<div>" + re.sub(r"<[^>]+>", " ", t) + "</div>").text_content()
    t = re.sub(r"\s+", " ", t).strip()
    print(kotwica, len(t), sum(c.isalpha() for c in t), len(re.findall(r"[^\W\d_]+", t)))
