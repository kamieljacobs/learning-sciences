import sys
from playwright.sync_api import sync_playwright
# gebruik: render_infographic.py <abs html> <png> [pdf]
# Ondersteunt meerdere A4-pagina's (.pagina): per pagina wordt de overloop gecontroleerd
# en een png gemaakt (<png> voor pagina 1, <png>-p2.png enz. voor volgende pagina's).
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 900, "height": 1200}, device_scale_factor=1.4)
    pg.goto("file://" + sys.argv[1]); pg.wait_for_timeout(700)
    maten = pg.evaluate("()=>[...document.querySelectorAll('.pagina')].map(e=>[e.scrollHeight,e.clientHeight])")
    fout = False
    for i, (s, c) in enumerate(maten, 1):
        print(f"pagina {i}: hoogte inhoud/pagina: [{s}, {c}]" + ("  ← LOOPT OVER" if s > c else ""))
        fout |= s > c
        pad = sys.argv[2] if i == 1 else sys.argv[2].replace('.png', f'-p{i}.png')
        pg.locator(".pagina").nth(i - 1).screenshot(path=pad)
    if len(sys.argv) > 3:
        pg.pdf(path=sys.argv[3], format="A4", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
    b.close()
    if fout:
        sys.exit("Inhoud loopt over de pagina heen.")
