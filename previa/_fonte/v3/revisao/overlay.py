"""Refaz slides do v3 por cima das artes existentes (fonte das fotos não está no repo).
spec: {saida, slides:[{nome, base, espelhar?, zoom?, foco_x?, titulo, subtitulo?, tamanho?, card?, veu?}]}"""
import json, sys, os, asyncio, base64, io
sys.path.insert(0, '/home/claude/dra-jennifer-mkt/previa/_fonte/v3')
from build3 import CSS, PAW, ARROW, TRACO, seta, CHECK, W, HG
from playwright.async_api import async_playwright
from PIL import Image, ImageOps

def base_img(s):
    im = Image.open(s['base']).convert('RGB')
    if s.get('espelhar') or s.get('zoom'):
        top, bot = 490, 1286
        ate = s.get('ate', bot)
        reg = im.crop((0, top, W, ate))
        if ate < bot:
            k = (bot-top)/(ate-top); reg = reg.resize((int(W*k), bot-top), Image.LANCZOS)
            x0 = int((reg.width-W)*s.get('foco_x', .5)); reg = reg.crop((x0, 0, x0+W, bot-top))
        if s.get('espelhar'): reg = ImageOps.mirror(reg)
        z = s.get('zoom', 1.0)
        if z != 1.0:
            w2, h2 = int(reg.width*z), int(reg.height*z)
            reg = reg.resize((w2, h2), Image.LANCZOS)
            fx = s.get('foco_x', .5)
            x0 = int((w2-W)*fx); y0 = int((h2-(bot-top))*s.get('foco_y', .5))
            reg = reg.crop((x0, y0, x0+W, y0+(bot-top)))
        im.paste(reg, (0, top))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=95)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

def html(s, i, n):
    css = (f"body{{background:url('{base_img(s)}') 0 0/1080px 1350px no-repeat}}"
           ".cobre{position:absolute;left:0;right:0;top:0;height:488px;background:linear-gradient(180deg,#FBEEF3 0,#F7E3EA 1350px) 0 0/1080px 1350px}"
           ".veu{top:488px;height:200px;background:linear-gradient(180deg,#F9E8EE 0%,rgba(249,232,238,0) 100%)}"
           ".foot{background:rgba(255,255,255,.97)}.card{background:#fff}"
           f".topo{{top:78px}}h1{{font-size:{s.get('tamanho',76)}px}}")
    corpo = ('<div class="cobre"></div>' + ('<div class="veu"></div>' if s.get('veu') else '')
             + f'<div class="topo"><h1>{s["titulo"]}</h1>'
             + (f'<p class="sub">{s["subtitulo"]}</p>' if s.get('subtitulo') else '') + TRACO + '</div>'
             + seta(935, 96)
             + (f'<div class="card"><span class="pata" style="color:#fff">{PAW}</span><p>{s["card"]}</p></div>' if s.get('card') else '')
             + f'<div class="foot"><span class="h">{PAW}@jenniferaragao.vet</span>'
             + (f'<span class="sw">ARRASTE {ARROW}</span>' if i < n else '') + '</div>')
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}{css}</style></head><body>{corpo}</body></html>'

async def main(spec):
    out = spec['saida']; os.makedirs(out, exist_ok=True); n = len(spec['slides'])
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = await b.new_page(viewport={'width': W, 'height': HG})
        for i, s in enumerate(spec['slides'], 1):
            f = os.path.join(out, f'_{i:02d}.html'); open(f, 'w').write(html(s, i, n))
            await pg.goto('file://' + f); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            av = await pg.evaluate(CHECK)
            png = os.path.join(out, f'{i:02d}.png'); await pg.screenshot(path=png)
            Image.open(png).convert('RGB').save(os.path.join(out, f'{i:02d}.jpg'), quality=90)
            print(i, s['nome'], 'OK' if not av else av)
        await b.close()
    ims = [Image.open(os.path.join(out, f'{k:02d}.jpg')).resize((360, 450)) for k in range(1, n+1)]
    g = Image.new('RGB', (n*372-12, 450), 'white')
    for k, im in enumerate(ims): g.paste(im, (k*372, 0))
    g.save(os.path.join(out, 'previa.png'))

asyncio.run(main(json.load(open(sys.argv[1]))))
