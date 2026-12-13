#!/usr/bin/env python3
"""Zet een gebouwde aflevering in podcasts/afleveringen.json.

Gebruik: voeg_toe.py <afleveringmap> <id> <nr> <titel> <reeks> <reeksId> <vraag> <beeld> [versie]
Tekst per hoofdstuk komt uit script.md (## N · Titel), [STILTE n]-regels vallen weg.
Duur per hoofdstuk wordt gemeten uit audio/N-N.mp3. Bestaande id wordt vervangen.
"""
import json, re, subprocess, sys, datetime
from pathlib import Path

map_, id_, nr, titel, reeks, reeksId, vraag, beeld = sys.argv[1:9]
versie = sys.argv[9] if len(sys.argv) > 9 else datetime.date.today().strftime('%Y%m%d')
map_ = Path(map_.rstrip('/')).resolve()
root = Path(__file__).resolve().parent.parent
tekst = (map_ / 'script.md').read_text(encoding='utf-8')
delen = re.split(r'^## (\d+) · (.+?)(?: \(.*\))?\s*$', tekst, flags=re.M)
hfd = []
for i in range(1, len(delen), 3):
    n, t, body = delen[i], delen[i + 1], delen[i + 2]
    pars = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', body)]
    pars = [p for p in pars if p and not re.fullmatch(r'\[STILTE \d+\]', p) and not p.startswith('---')]
    pars = [re.sub(r'\[STILTE \d+\]', '', p).strip() for p in pars]
    audio = map_ / 'audio' / f'{n}-{n}.mp3'
    duur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', str(audio)]).decode())
    hfd.append({'titel': t.strip(), 'src': f'{audio.relative_to(root).as_posix()}?v={versie}',
                'duur': round(duur), 'tekst': '</p><p>'.join(pars)})
p = root / 'podcasts' / 'afleveringen.json'
d = json.loads(p.read_text(encoding='utf-8'))
nieuw = {'id': id_, 'nr': int(nr), 'titel': titel, 'reeks': reeks, 'reeksId': reeksId, 'vraag': vraag,
         'beeld': beeld, 'stem': 'Remko', 'datum': datetime.date.today().isoformat(), 'hoofdstukken': hfd}
oud = [e for e in d['afleveringen'] if e['id'] == id_]
if oud and 'infographic' in oud[0]:
    nieuw['infographic'] = oud[0]['infographic']
d['afleveringen'] = [e for e in d['afleveringen'] if e['id'] != id_] + [nieuw]
p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
print(id_, len(hfd), 'delen', round(sum(h['duur'] for h in hfd) / 60, 1), 'min')
