#!/usr/bin/env python3
"""Bouwt bronnen/register.csv uit ruwe OpenAlex-JSON (buiten de repo) + handmatige velden in bronnen/handmatig.json.

Gebruik: python3 scripts/maak_register.py <map met ruwe json>
Automatisch (objectief): metadata, citaties, impact-tag (citaties per jaar), thema-tags (trefwoorden in titel; voorstel).
Handmatig (bronnen/handmatig.json, per DOI): leesniveau, gebruikt_in, relevantie (+status), samenvatting, steekproef.
Letterlijke abstracts komen NIET in de repo (auteursrecht); alleen eigen woorden.
"""
import csv, json, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
RUW = pathlib.Path(sys.argv[1])
JAAR_NU = 2026
ONDERZOEKERS = {"molenaar": "Molenaar", "baars": "Baars", "knoop": "Knoop-van Campen", "woezik": "Van Woezik"}
THEMA = [
    ("hybride-ai", r"hybrid|human-ai|human‐ai|artificial intelligence|\bai\b|aied"),
    ("generatieve-ai", r"generative|chatgpt|large language|llm"),
    ("zelfregulatie", r"self-regulat|self‐regulat|\bsrl\b|metacogni|regulat"),
    ("inspanning-monitoring", r"effort|monitoring|judgment|cognitive load"),
    ("dashboards", r"dashboard|visuali"),
    ("adaptieve-technologie", r"adaptive|personali|scaffold|tutor|snappet"),
    ("zelfsturing", r"self-directed|self‐directed|open space"),
    ("agency", r"agency|control"),
    ("modelling", r"model(l)?ing example|video model"),
    ("multimodale-data", r"multimodal|multichannel|eye.?track|gaze|electrodermal|physiolog|trace data|think-aloud"),
    ("motivatie-emotie", r"motivat|emotion|enjoy|belonging|affect"),
    ("leraar", r"teacher|teaching"),
    ("dyslexie", r"dyslexi"),
]
def impact(cit, jaar):
    j = max(1, JAAR_NU - (jaar or JAAR_NU) + 1); r = cit / j
    return ("zeer-hoog" if r >= 40 else "hoog" if r >= 15 else "middel" if r >= 5 else "laag"), round(r, 1)
def auto_rel(themas, titel):
    if "dyslexie" in themas or re.search(r"medical|clinical|parkinson|resident|intraprofessional", titel, re.I): return "rand"
    if set(themas) & {"hybride-ai", "agency", "modelling", "zelfsturing", "generatieve-ai"}: return "kern"
    if set(themas) & {"zelfregulatie", "inspanning-monitoring", "dashboards", "adaptieve-technologie", "motivatie-emotie"}: return "nuttig"
    return "rand"
hand = json.load(open(ROOT / "bronnen/handmatig.json"))
werken = {}
for key, naam in ONDERZOEKERS.items():
    for w in json.load(open(RUW / f"{key}.json")):
        d = werken.setdefault(w["id"], {"w": w, "wie": set()}); d["wie"].add(naam)
rijen = []
for d in werken.values():
    w = d["w"]; doi = (w.get("doi") or "").replace("https://doi.org/", "")
    titel = w.get("title") or ""
    bron = ((w.get("primary_location") or {}).get("source") or {}).get("display_name", "")
    imp, cpj = impact(w.get("cited_by_count", 0), w.get("publication_year"))
    themas = [t for t, p in THEMA if re.search(p, titel, re.I)]
    h = hand.get(doi.lower(), {}) if doi else {}
    rijen.append({
        "doi": doi, "titel": titel, "auteurs": "; ".join(a["author"]["display_name"] for a in w.get("authorships", [])),
        "jaar": w.get("publication_year"), "bron": bron, "type": w.get("type"),
        "onderzoekers": "; ".join(sorted(d["wie"])), "citaties": w.get("cited_by_count", 0), "citaties_per_jaar": cpj,
        "impact": imp, "open_access": (w.get("open_access") or {}).get("oa_status", ""),
        "oa_link": (w.get("open_access") or {}).get("oa_url") or "",
        "thema": "; ".join(h.get("thema", themas)), "thema_status": "vastgesteld" if "thema" in h else "voorstel (trefwoorden)",
        "relevantie": h.get("relevantie") or auto_rel(themas, titel), "relevantie_status": h.get("relevantie_status") or "voorstel (automatisch, ongelezen)",
        "leesniveau": h.get("leesniveau", "alleen titel"), "gebruikt_in": h.get("gebruikt_in", ""),
        "samenvatting": h.get("samenvatting", ""), "steekproef": h.get("steekproef", ""),
        "openalex": w["id"],
    })
for e in hand.get("_extra", []): rijen.append(e)
rijen.sort(key=lambda r: (r["gebruikt_in"] == "", -(r["citaties"] or 0)))
with open(ROOT / "bronnen/register.csv", "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=list(rijen[0])); wr.writeheader(); wr.writerows(rijen)
json.dump(rijen, open(ROOT / "bronnen/register.json", "w"), ensure_ascii=False, indent=0)
print(len(rijen), "werken;", sum(1 for r in rijen if r["gebruikt_in"]), "gebruikt")
