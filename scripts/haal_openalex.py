"""Haalt alle werken van de vier onderzoekers op uit OpenAlex en bewaart de ruwe JSON (buiten de repo)."""
import json, sys, time, urllib.request, pathlib
AUTEURS = {"molenaar":"A5037990414","baars":"A5015426966","knoop":"A5033943799","woezik":"A5038983987"}
UIT = pathlib.Path(sys.argv[1])
SEL = "id,doi,title,publication_year,type,cited_by_count,authorships,primary_location,open_access,best_oa_location,abstract_inverted_index"
def get(url):
    with urllib.request.urlopen(url, timeout=60) as r: return json.load(r)
for naam, aid in AUTEURS.items():
    werken, cursor = [], "*"
    while cursor:
        d = get(f"https://api.openalex.org/works?filter=author.id:{aid}&per_page=200&cursor={cursor}&select={SEL}")
        werken += d["results"]; cursor = d["meta"].get("next_cursor")
        if not d["results"]: break
        time.sleep(0.3)
    (UIT/f"{naam}.json").write_text(json.dumps(werken, ensure_ascii=False))
    print(naam, len(werken))
