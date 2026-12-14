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
    tegels.append(f'''<a class="tab" href="#{r['id']}" data-tab="{r['id']}"><img src="{r['cover']}" alt=""><span><span class="tt">{e(r['titel'])}</span><span class="tm">{len(afl)} afl. · {mins} min</span></span></a>''')
    rijen = []
    for a in afl:
        inf = a.get('infographic'); p = pdf(inf)
        knoppen = [f'<a class="knop" href="podcasts/index.html#{a["id"]}">▶ Luister</a>']
        if inf:
            knoppen.append(f'<a class="knop stil" href="{inf}">Studiekaart</a>')
        if p:
            knoppen.append(f'<a class="knop stil" href="{p}" download>Pdf</a>')
        rijen.append(f'''    <li class="afl"><div class="ai"><div class="at"><span class="anr">{a['nr']}</span>{e(a['titel'])} <span class="am">{duur(a)} min</span></div><div class="av">{e(a.get('vraag',''))}</div></div><div class="ak">{' '.join(knoppen)}</div></li>''')
    secties.append(f'''  <section class="reeks paneel" id="{r['id']}">
   <div class="rk"><h2>{e(r['titel'])}</h2><p>{e(r['kort'])} <span class="ond">{e(r['onderzoekers'])}</span></p></div>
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
.tabs{{position:sticky;top:0;z-index:5;display:flex;gap:6px;overflow-x:auto;padding:8px 0;margin:10px 0 0;background:var(--bg,inherit);border-bottom:1px solid var(--line2)}}
.tab{{display:flex;align-items:center;gap:8px;flex:0 0 auto;padding:6px 12px 6px 6px;border:1px solid var(--line2);border-radius:999px;color:inherit;text-decoration:none;background:var(--surface)}}
.tab img{{width:28px;height:28px;border-radius:50%;object-fit:cover}}
.tab .tt{{display:block;font:700 14px/1.15 var(--titel)}}
.tab .tm{{display:block;font:500 11px var(--meta);color:var(--text3)}}
.tab.actief{{border-color:var(--text);box-shadow:inset 0 0 0 1px var(--text)}}
.reeks{{margin:14px 0 24px;scroll-margin-top:70px}}
.js .reeks.paneel{{display:none}}.js .reeks.paneel.toon{{display:block}}
.rk h2{{font-size:22px;margin:0 0 2px}}
.rk p{{color:var(--text2);margin:0;font-size:15px}}
.rk .ond{{font:500 12px var(--meta);color:var(--text3)}}
.afls{{list-style:none;padding:0;margin:10px 0 0;display:grid;gap:6px}}
.afl{{display:flex;justify-content:space-between;align-items:center;gap:12px;background:var(--surface);border:1px solid var(--line2);border-radius:var(--radius);padding:8px 12px}}
.at{{font:700 16px/1.25 var(--titel)}}
.anr{{display:inline-block;min-width:1.4em;color:var(--text3)}}
.av{{color:var(--text2);font-size:14px;margin-top:1px}}
.am{{font:500 11px var(--meta);color:var(--text3);margin-left:4px}}
.ak{{display:flex;flex-wrap:nowrap;gap:5px;flex:0 0 auto}}
.ak .knop{{padding:4px 10px;font-size:13px}}
details.extra{{margin:10px 0;border-top:1px solid var(--line2);padding-top:8px}}
details.extra summary{{cursor:pointer;font:700 16px var(--titel)}}
.komt,.bron li{{color:var(--text2)}}
@media (max-width:640px){{.tool-kop .mono,.tool-kop p,.stats{{display:none}}.tool-kop h1{{margin:6px 0 0}}.rk p{{font-size:14px}}.afl{{flex-direction:column;align-items:stretch}}.ak{{flex-wrap:wrap}}.av{{display:none}}}}
</style>
</head>
<body>
<div class="wrap">
  <nav class="sitenav" aria-label="Site"><a class="merk" href="index.html">Learning sciences</a><a href="#reeksen">Reeksen</a><a href="podcasts/index.html">Speler</a><a href="bronnen.html">Bronnen</a><span class="rechts"><button class="icoon" type="button" data-thema-knop aria-label="Wissel licht en donker"></button></span></nav>
  <header class="tool-kop">
    <div class="mono">Persoonlijke studiesite · theoretisch kader</div>
    <h1>Learning sciences</h1>
    <p>Een theoretisch kader op promotieniveau: podcasts, met per aflevering een studiekaart van twee A4-pagina's (mechanisme, begrippen, wortels, bewijs, verbanden, toetsvragen).</p>
    <div class="stats">{stats}</div>
  </header>
  <nav class="tabs" id="reeksen" aria-label="Reeksen">
   {chr(10).join(tegels)}
  </nav>
{chr(10).join(secties)}
  <details class="extra"><summary>Komt nog</summary>
   <ol class="komt">{komt_html}</ol>
   <p class="komt">De volledige verzamellijst met ideeën staat in <code>podcasts/onderwerpen.md</code> in de repository.</p>
  </details>
  <details class="extra"><summary>Werkwijze</summary>
   <ul class="bron">
    <li>Alleen bronnen uit OpenAlex of Europe PMC, met DOI. Per bron staat erbij of de volledige tekst, alleen de samenvatting of alleen de titel gelezen is (<a href="bronnen.html">bronnenregister</a>).</li>
    <li>Elke bewering in een aflevering is gekoppeld aan een studie (zie de kop van elk script). Eigen interpretaties worden in de aflevering hardop zo genoemd.</li>
    <li>Elk script en elke studiekaart is vóór publicatie gecontroleerd door een aparte controle-agent. Steekproeven door mij staan in het register.</li>
   </ul>
  </details>
  <footer class="tool-voet">Persoonlijke studiesite van Kamiel Jacobs. Podcasts gemaakt met Claude en ElevenLabs (stem Remko). Gegevens over publicaties: OpenAlex (CC0).</footer>
</div>
<script>
(function(){{
  var d=document.documentElement; d.classList.add('js');
  var tabs=[].slice.call(document.querySelectorAll('.tab')), pan=[].slice.call(document.querySelectorAll('.paneel'));
  function toon(id,scroll){{
    if(!document.getElementById(id)) id=pan[0]&&pan[0].id;
    pan.forEach(function(p){{p.classList.toggle('toon',p.id===id)}});
    tabs.forEach(function(t){{t.classList.toggle('actief',t.dataset.tab===id)}});
    try{{localStorage.setItem('ls-reeks',id)}}catch(e){{}}
  }}
  tabs.forEach(function(t){{t.addEventListener('click',function(ev){{ev.preventDefault();toon(t.dataset.tab);history.replaceState(null,'','#'+t.dataset.tab)}})}});
  var start=location.hash.slice(1); if(!start){{try{{start=localStorage.getItem('ls-reeks')}}catch(e){{}}}}
  toon(start||'');
}})();
</script>
</body>
</html>
'''
(root / 'index.html').write_text(page, encoding='utf-8')
print('index.html:', stats, '| komt nog:', komt)
