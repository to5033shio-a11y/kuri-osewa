"""切りぬいた表情画像（背景透明PNG）を、アプリのスプライト規格（280x250・足もと y=246）にそろえて webp で保存する。
使い方: python3 tools/fit_sprite.py 入力.png src/sprites/名前.webp [倍率]
倍率は 2026-12 のシート（1536px幅）で 1.37。別のシートは「正面の顔の体の幅が約200px」になる倍率にする。"""
import sys
from PIL import Image, ImageFilter
import numpy as np
src, dst = sys.argv[1], sys.argv[2]
s = float(sys.argv[3]) if len(sys.argv) > 3 else 1.37
im = Image.open(src).convert('RGBA')
a = np.array(im)[..., 3]
ys, xs = np.nonzero(a > 10)
im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
w, h = round(im.width * s), round(im.height * s)
k = min(1, 276 / w, 244 / h)
w, h = round(w * k), round(h * k)
im = im.resize((w, h), Image.LANCZOS)
r, g, b, al = im.split()
rgb = Image.merge('RGB', (r, g, b)).filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
im = Image.merge('RGBA', (*rgb.split(), al))
c = Image.new('RGBA', (280, 250), (0, 0, 0, 0))
c.paste(im, ((280 - w) // 2, 246 - h), im)
c.save(dst, 'WEBP', quality=90, method=6)
print(dst, w, h)
