import sys
from playwright.sync_api import sync_playwright
# gebruik: render.py <html> <png> [pdf]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":900,"height":1200},device_scale_factor=1.4)
    pg.goto("file://"+sys.argv[1]); pg.wait_for_timeout(600)
    over=pg.evaluate("()=>{const e=document.querySelector('.pagina');return [e.scrollHeight,e.clientHeight]}")
    print("hoogte inhoud/pagina:",over)
    pg.locator(".pagina").screenshot(path=sys.argv[2])
    if len(sys.argv)>3: pg.pdf(path=sys.argv[3],format="A4",print_background=True,margin={"top":"0","bottom":"0","left":"0","right":"0"})
    b.close()
