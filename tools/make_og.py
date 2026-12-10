#!/usr/bin/env python3
"""Render assets/img/og-image.png (1200x630) with the name, title and, when present, the headshot."""
import asyncio, os, pathlib
from playwright.async_api import async_playwright
root=pathlib.Path(__file__).resolve().parent.parent
photo=(root/"assets/img/headshot-1200.jpg")
img=f'<img src="{photo.as_uri()}">' if photo.exists() else '<span class="mono">NK</span>'
html=f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:PF;src:url({(root/"assets/fonts/playfair.woff2").as_uri()});font-weight:400 900}}
@font-face{{font-family:SS;src:url({(root/"assets/fonts/sourcesans3.woff2").as_uri()});font-weight:200 900}}
*{{box-sizing:border-box}}body{{margin:0;width:1200px;height:630px;font-family:SS;color:#F6EEDC;
background:radial-gradient(700px 420px at 88% -10%,rgba(245,194,107,.32),transparent 70%),linear-gradient(150deg,#0A1330,#0F1B3D 50%,#1F3A8A);position:relative;overflow:hidden}}
.chk{{position:absolute;left:0;right:0;bottom:0;height:44px;background:conic-gradient(#F6EEDC 25%,#0F1B3D 0 50%,#F6EEDC 0 75%,#0F1B3D 0) 0 0/44px 44px;opacity:.9}}
.t{{position:absolute;left:80px;top:150px;width:680px}}
.k{{display:inline-block;border:2px solid #E8B04A;color:#F5C26B;border-radius:99px;padding:6px 20px;font-size:22px;letter-spacing:.1em;text-transform:uppercase;font-weight:600}}
h1{{font-family:PF;font-size:84px;margin:26px 0 12px;line-height:1.05}}
h2{{font-family:PF;font-weight:500;font-size:31px;line-height:1.3;margin:0;color:#F5C26B}}
.rule{{width:90px;height:4px;background:#9E1B32;margin:26px 0 20px}}
p{{font-size:26px;margin:0;color:#e8e1cd}}
.a{{position:absolute;right:90px;top:70px;width:340px;height:425px;border-radius:170px 170px 20px 20px;border:4px solid #E8B04A;background:linear-gradient(180deg,#1F3A8A,#0F1B3D);overflow:hidden;box-shadow:0 0 0 12px rgba(232,176,74,.14)}}
.a img{{width:100%;height:100%;object-fit:cover;object-position:50% 20%}}.mono{{display:grid;place-items:center;height:100%;font-family:PF;font-size:110px;font-weight:700;color:rgba(246,238,220,.85)}}
</style><div class="t"><span class="k">Open to CV Engineer roles</span><h1>Nishtha Kalia</h1><h2>Computer Vision &amp; Deep Learning Engineer<br>(Medical Imaging AI)</h2><div class="rule"></div><p>nishthaakalia.github.io</p></div><div class="a">{img}</div><div class="chk"></div>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1200,"height":630})
        tmp=root/'tools/_og.html'; tmp.write_text(html); await pg.goto(tmp.as_uri()); await pg.wait_for_timeout(800); tmp.unlink()
        await pg.screenshot(path=str(root/"assets/img/og-image.png")); await b.close()
asyncio.run(main())
