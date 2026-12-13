#!/usr/bin/env python3
"""Basiscontrole van de bronnenadministratie (vervangt geen inhoudelijke controle).

- elke bron met 'gebruikt_in' heeft een leesniveau dat niet 'alleen titel' is;
- elke DOI die in een script.md staat, staat in het register;
- elke aflevering met een script wordt in het register genoemd.
Gebruik: python3 scripts/controle.py
"""
import csv, glob, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
rij = list(csv.DictReader(open(ROOT / "bronnen/register.csv")))
dois = {r["doi"].lower() for r in rij if r["doi"]}
fout = 0
for r in rij:
    if r["gebruikt_in"] and r["leesniveau"] in ("", "alleen titel"):
        print("GEEN LEESNIVEAU:", r["titel"][:80]); fout += 1
for p in sorted(glob.glob(str(ROOT / "podcasts/*/*/script.md"))):
    t = open(p).read()
    for d in re.findall(r"10\.\d{4,9}/[^\s);,]+", t):
        if d.lower().rstrip(".") not in dois:
            print("DOI NIET IN REGISTER:", d, "in", p); fout += 1
    nr = re.search(r"aflevering (\d+)", t)
    if nr and not any(f"afl. {nr.group(1)}" in r["gebruikt_in"] for r in rij):
        print("AFLEVERING NIET IN REGISTER:", p); fout += 1
print("OK" if not fout else f"{fout} probleem/problemen")
sys.exit(1 if fout else 0)
