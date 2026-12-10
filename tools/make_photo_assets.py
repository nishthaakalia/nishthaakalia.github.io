#!/usr/bin/env python3
"""Build headshot assets from a source photo (EXIF/location metadata is dropped by re-encoding).

usage: make_photo_assets.py SRC.jpg X Y W H   (crop box in source pixels, 4:5 portrait, face-centred)
writes: assets/img/headshot-800.webp (800x1000), assets/img/headshot-1200.jpg (1200x1500),
        assets/img/avatar-400.png (400x400 circular crop of the upper part of the crop)
"""
import sys
from PIL import Image
src,x,y,w,h=sys.argv[1],*map(int,sys.argv[2:6])
im=Image.open(src); im=Image.open(src).convert("RGB")  # new image object: no EXIF carried over
c=im.crop((x,y,x+w,y+h))
c.resize((800,1000),Image.LANCZOS).save("assets/img/headshot-800.webp","WEBP",quality=84,method=6)
c.resize((1200,1500),Image.LANCZOS).save("assets/img/headshot-1200.jpg","JPEG",quality=88,optimize=True,progressive=True)
side=min(w,int(h*0.62)); sq=c.crop(((w-side)//2,0,(w-side)//2+side,side)).resize((400,400),Image.LANCZOS)
from PIL import ImageDraw
m=Image.new("L",(400,400),0); ImageDraw.Draw(m).ellipse((0,0,399,399),fill=255)
o=Image.new("RGBA",(400,400),(0,0,0,0)); o.paste(sq,(0,0),m); o.save("assets/img/avatar-400.png",optimize=True)
import pathlib
idx=pathlib.Path("index.html"); h=idx.read_text()
tag='<img src="/assets/img/headshot-800.webp" width="800" height="1000" alt="Portrait of Nishtha Kalia" fetchpriority="high">'
if "<!--HEADSHOT-->" in h: idx.write_text(h.replace("<!--HEADSHOT-->",tag))
print("ok: headshot assets written; run tools/make_og.py next")
