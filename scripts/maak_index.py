#!/usr/bin/env python3
"""Bouwt index.html opnieuw uit podcasts/reeksen.json, podcasts/afleveringen.json en podcasts/onderwerpen.md.

Gebruik: python3 scripts/maak_index.py   (draai na elke nieuwe aflevering of reeks)
Een nieuwe reeks: voeg hem toe aan podcasts/reeksen.json (id = reeksId in afleveringen.json).
"""
import json, re, html, glob
from pathlib import Path

root = Path(__file__).resolve().parent.parent
R = json.loads((root / 'podcasts/reeksen.json').read_text(encoding='utf-8'))['reeksen']
A = json.loads((root / 'podcasts/afleveringen.json').read_text(encoding='utf-8'))['afleveringen']
e = html.escape

def duur(a):
    return round(sum(h['duur'] for h in a['hoofdstukken']) / 60)

def pdf(inf):
    if not inf:
        return None
    stam = Path(inf).stem
    g = sorted(glob.glob(str(root / f'infographics/pdf/{stam}-*.pdf')))
    return Path(g[0]).relative_to(root).as_posix() if g else None

# komende onderwerpen uit de volgorde in onderwerpen.md
ond = (root / 'podcasts/onderwerpen.md').read_text(encoding='utf-8')
m = re.search(r'## Volgorde[^\n]*\n(.+?)\n', ond)
klaar = {r['titel'].lower() for r in R}
komt = []
if m:
    for t in re.split(r'\s·\s', m.group(1)):
        t = re.sub(r'^\d+\.\s*', '', t).strip()
        if t and t.lower() not in klaar:
            komt.append(t)

tot_afl = len(A); tot_min = sum(duur(a) for a in A)
try:
    nbron = len(json.loads((root / 'bronnen/register.json').read_text(encoding='utf-8')))
except Exception:
    nbron = None

tegels, secties = [], []
for r in R:
    afl = sorted([a for a in A if a.get('reeksId') == r['id']], key=lambda a: a['nr'])
    if not afl:
        continue
    mins = sum(duur(a) for a in afl)
    tegels.append(f'''<a class="tegel" href="#{r['id']}"><img src="{r['cover']}" alt=""><span class="tn">Reeks {r['nr']}</span><span class="tt">{e(r['titel'])}</span><span class="tm">{len(afl)} afleveringen · {mins} min</span></a>''')
    rijen = []
    for a in afl:
        inf = a.get('infographic'); p = pdf(inf)
        knoppen = [f'<a class="knop" href="podcasts/index.html#{a["id"]}">▶ Luister</a>']
        if inf:
            knoppen.append(f'<a class="knop stil" href="{inf}">Studiekaart</a>')
        if p:
            knoppen.append(f'<a class="knop stil" href="{p}" download>Pdf</a>')
        rijen.append(f'''    <li class="afl"><img src="{a['beeld']}" alt=""><div class="ai"><div class="at"><span class="anr">{a['nr']}</span>{e(a['titel'])}</div><div class="av">{e(a.get('vraag',''))}</div><div class="am">{duur(a)} min · {len(a['hoofdstukken'])} delen</div><div class="ak">{' '.join(knoppen)}</div></div></li>''')
    secties.append(f'''  <section class="reeks" id="{r['id']}">
   <div class="rk"><span class="mono">Reeks {r['nr']} · {len(afl)} afleveringen · {mins} min</span><h2>{e(r['titel'])}</h2><p>{e(r['kort'])}</p><p class="ond">{e(r['onderzoekers'])}</p></div>
   <ol class="afls">
{chr(10).join(rijen)}
   </ol>
  </section>''')

komt_html = ''.join(f'<li>{e(t)}</li>' for t in komt)
stats = f'{len(tegels)} reeksen · {tot_afl} afleveringen · {tot_min} minuten' + (f' · {nbron} bronnen in het register' if nbron else '')

page = f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<script>(function(){{try{{var t=localStorage.getItem('thema');document.documentElement.setAttribute('data-theme',t==='light'?'light':'dark')}}catch(e){{document.documentElement.setAttribute('data-theme','dark')}}}})();</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Learning sciences</title>
<link rel="icon" href="img/logo.webp">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&family=IBM+Plex+Mono:wght@500;600&display=swap">
<link rel="stylesheet" href="assets/huisstijl.css">
<script src="assets/huisstijl.js"></script>
<style>
.wrap{{max-width:900px;margin:0 auto;padding:0 18px}}
h2{{font:700 26px/1.2 var(--titel);margin:4px 0 6px}}
h3{{font:700 20px/1.2 var(--titel);margin:30px 0 10px}}
.stats{{font:500 13px var(--meta);color:var(--text3);letter-spacing:.04em;margin-top:10px}}
.tegels{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px;margin:14px 0 8px}}
.tegel{{display:flex;flex-direction:column;gap:4px;background:var(--surface);border:1px solid var(--line2);border-radius:var(--radius);padding:14px;color:inherit;text-decoration:none}}
.tegel:hover{{border-color:var(--text3)}}
.tegel img{{width:56px;height:56px;border-radius:50%;object-fit:cover;margin-bottom:6px}}
.tn{{font:600 11px var(--meta);color:var(--text3);letter-spacing:.08em;text-transform:uppercase}}
.tt{{font:700 18px/1.2 var(--titel)}}
.tm{{font:500 12px var(--meta);color:var(--text3)}}
.reeks{{margin:34px 0;padding-top:18px;border-top:1px solid var(--line2);scroll-margin-top:16px}}
.rk p{{color:var(--text2);margin:4px 0}}
.rk .ond{{font:500 12px var(--meta);color:var(--text3)}}
.afls{{list-style:none;padding:0;margin:14px 0 0;display:grid;gap:10px}}
.afl{{display:grid;grid-template-columns:64px 1fr;gap:14px;align-items:start;background:var(--surface);border:1px solid var(--line2);border-radius:var(--radius);padding:12px 14px}}
.afl img{{width:64px;height:64px;border-radius:50%;object-fit:cover}}
.at{{font:700 18px/1.25 var(--titel)}}
.anr{{display:inline-block;min-width:1.6em;color:var(--text3)}}
.av{{color:var(--text2);margin-top:2px}}
.am{{font:500 12px var(--meta);color:var(--text3);margin-top:4px}}
.ak{{margin-top:8px;display:flex;flex-wrap:wrap;gap:6px}}
.ak .knop{{padding:5px 12px;font-size:14px}}
.komt{{color:var(--text2)}}
.bron li{{margin:6px 0;color:var(--text2)}}
@media (max-width:560px){{.afl{{grid-template-columns:44px 1fr}}.afl img{{width:44px;height:44px}}.tegels{{grid-template-columns:1fr;gap:8px}}.tegel{{display:grid;grid-template-columns:44px 1fr;column-gap:12px;padding:10px 12px}}.tegel img{{width:44px;height:44px;margin:0;grid-row:span 3}}}}
</style>
</head>
<body>
<div class="wrap">
  <nav class="sitenav" aria-label="Site"><a class="merk" href="index.html">Learning sciences</a><a href="#reeksen">Reeksen</a><a href="podcasts/index.html">Speler</a><a href="bronnen.html">Bronnen</a><span class="rechts"><button class="icoon" type="button" data-thema-knop aria-label="Wissel licht en donker"></button></span></nav>
  <header class="tool-kop">
    <div class="mono">Persoonlijke studiesite · theoretisch kader</div>
    <h1>Learning sciences</h1>
    <p>Een theoretisch kader op promotieniveau, om naar te luisteren. Elke reeks bestaat uit podcasts met per aflevering een studiekaart van twee A4-pagina's: het oorzaak-gevolgmechanisme, kernbegrippen, de wortels in eerdere literatuur, de sterkte van het bewijs, verbanden met de andere reeksen en toetsvragen.</p>
    <div class="stats">{stats}</div>
  </header>
  <h3 id="reeksen">Reeksen</h3>
  <div class="tegels">
   {chr(10).join(tegels)}
  </div>
{chr(10).join(secties)}
  <section class="reeks">
   <h2>Komt nog</h2>
   <ol class="komt">{komt_html}</ol>
   <p class="komt">De volledige verzamellijst met ideeën staat in <code>podcasts/onderwerpen.md</code> in de repository.</p>
  </section>
  <section class="reeks">
   <h2>Werkwijze</h2>
   <ul class="bron">
    <li>Alleen bronnen uit OpenAlex of Europe PMC, met DOI. Per bron staat erbij of de volledige tekst, alleen de samenvatting of alleen de titel gelezen is (<a href="bronnen.html">bronnenregister</a>).</li>
    <li>Elke bewering in een aflevering is gekoppeld aan een studie (zie de kop van elk script). Eigen interpretaties worden in de aflevering hardop zo genoemd.</li>
    <li>Elk script en elke studiekaart is vóór publicatie gecontroleerd door een aparte controle-agent. Steekproeven door mij staan in het register.</li>
   </ul>
  </section>
  <footer class="tool-voet">Persoonlijke studiesite van Kamiel Jacobs. Podcasts gemaakt met Claude en ElevenLabs (stem Remko). Gegevens over publicaties: OpenAlex (CC0).</footer>
</div>
</body>
</html>
'''
(root / 'index.html').write_text(page, encoding='utf-8')
print('index.html:', stats, '| komt nog:', komt)
