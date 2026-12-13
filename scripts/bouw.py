#!/usr/bin/env python3
"""Stelt de hoofdstukken van een podcastaflevering samen uit losse takes.

Gebruik:  python3 podcasts/bouw.py <map van de aflevering> <map met ruwe takes>
  - <aflevering>/segmenten.json: hoofdstukken (nr, titel, vwo, segmenten) en segmenten (id, tekst, stilte)
  - <ruwe takes>/<segment-id>.mp3: één take per segment (buiten de repo bewaren)

Opbouw per hoofdstuk (Kamiel 9 dec 2026: geen muziek, geen piepje):
  0,3 s stilte
  segmenten; na een denkvraag alleen stilte (veld 'stilte', in seconden), dan 0,3 s extra
  1,2 s staart; vaste versterking naar −16 LUFS + begrenzer (−1,5 dB), géén loudnorm; mono 128 kbit/s (64k gaf hoorbaar korrelig randje onder de stem, Kamiel 13 dec 2026)
Schrijft <aflevering>/audio/<i>-<nr>.mp3 en zet 'bestand' en 'duur' terug in segmenten.json.
"""
import re, json, subprocess, sys, os

HIER = os.path.dirname(os.path.abspath(__file__))
GELUID = os.path.join(os.path.dirname(HIER), 'podcasts', 'geluid')
ROOT = os.path.dirname(HIER)


def stilte(n):
    return ['-f', 'lavfi', '-t', str(n), '-i', 'anullsrc=r=44100:cl=mono']


def main(afl, ruw):
    pad = os.path.join(afl, 'segmenten.json')
    d = json.load(open(pad))
    S = {s['id']: s for s in d['segmenten']}
    os.makedirs(os.path.join(afl, 'audio'), exist_ok=True)
    for i, h in enumerate(d['hoofdstukken']):
        ins = []
        def add(a):
            ins.append(a)
        add(stilte(0.3))  # Kamiel 9 dec 2026: geen intro- of overgangsmuziek
        for sid in h['segmenten']:
            add(['-i', os.path.join(ruw, sid + '.mp3')])
            if S[sid].get('stilte'):
                add(stilte(S[sid]['stilte'] + 0.3))
        add(stilte(1.2))
        n = len(ins)
        fc = ''.join(f'[{k}]aresample=44100,aformat=channel_layouts=mono[a{k}];' for k in range(n))
        # Geen meeregelende loudnorm: zonder intromuziek schroeft die de pauzes op tot hoorbare ruis
        # (Kamiel 10 en 13 dec 2026). Eerst samenvoegen, luidheid meten, dan één vaste versterking + begrenzer.
        fc += ''.join(f'[a{k}]' for k in range(n)) + f'concat=n={n}:v=0:a=1[o]'
        naam = f"{i}-{h['nr']}.mp3"
        uit = os.path.join(afl, 'audio', naam)
        tmp = uit + '.tmp.wav'
        args = [x for a in ins for x in a]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *args, '-filter_complex', fc, '-map', '[o]',
                        '-ac', '1', '-ar', '44100', tmp], check=True)
        meting = subprocess.run(['ffmpeg', '-v', 'info', '-i', tmp, '-af', 'ebur128', '-f', 'null', '-'],
                                capture_output=True, text=True).stderr
        I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', meting)[-1])
        winst = -16.0 - I
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af',
                        f'volume={winst:.2f}dB,alimiter=limit=0.84:level=disabled',
                        '-ac', '1', '-ar', '44100', '-b:a', '128k', uit], check=True)
        os.remove(tmp)
        # Ruiscontrole (Kamiel 13 dec 2026): stiltes moeten stil zijn; p5 van RMS per 0,1 s ≤ −65 dB.
        o = subprocess.run(['ffmpeg', '-v', 'error', '-i', uit, '-af',
                            'asetnsamples=4410,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-',
                            '-f', 'null', '-'], capture_output=True, text=True).stdout
        rms = sorted(float(x.split('=')[1]) for x in o.splitlines() if 'RMS_level=' in x and 'inf' not in x)
        p5 = rms[int(len(rms) * 0.05)] if rms else 0
        if p5 > -65:
            sys.exit(f'RUIS: {naam} heeft een ruisvloer van {p5:.1f} dB (grens −65). Niet publiceren.')
        duur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                              '-of', 'csv=p=0', uit]))
        h['bestand'] = os.path.relpath(uit, ROOT)
        h['duur'] = round(duur)
        print(naam, h['duur'], 's')
    json.dump(d, open(pad, 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
