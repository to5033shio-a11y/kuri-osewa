# ★ごとに ふえる おつまみ・おさけ の絵（コードで描く SVG）
import os
OUT = os.path.join(os.path.dirname(__file__), '..', 'src', 'assets')
B = '#5a3a22'
S = 'stroke="%s" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"' % B
S2 = 'stroke="%s" stroke-width="2" stroke-linecap="round" fill="none"' % B
def svg(w, h, body):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d">%s</svg>' % (w, h, body)
def plate(cx, cy, rx, ry, col='#f6f1e7'):
    return '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" %s/><ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="none" stroke="#d9cfbd" stroke-width="2"/>' % (cx, cy, rx, ry, col, S, cx, cy - 1, rx - 9, ry - 5)
F = {}
# からあげ
k = plate(70, 66, 58, 18)
k += '<path d="M30 60q-6-16 10-20q14-4 18 6" fill="#9cc96b" %s/>' % S
import math, random
rr = random.Random(5)
def blob(cx, cy, r, n=9):
    pts = [(cx + math.cos(i / n * 6.283) * r * rr.uniform(.82, 1.08), cy + math.sin(i / n * 6.283) * r * .82 * rr.uniform(.82, 1.08)) for i in range(n)]
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    d = 'M%.1f %.1f' % mids[-1] + ''.join('Q%.1f %.1f %.1f %.1f' % (pts[i][0], pts[i][1], mids[i][0], mids[i][1]) for i in range(n)) + 'Z'
    return d
for x, y, r in [(50, 48, 16), (80, 44, 17), (64, 58, 16), (94, 58, 14)]:
    k += '<path d="%s" fill="#d48a36" %s/>' % (blob(x, y, r), S)
    k += '<path d="%s" fill="#e9ab55" opacity=".8"/>' % blob(x - 3, y - 4, r * .5, 7)
    k += '<path d="M%d %dl3 2M%d %dl3-2M%d %dl2 3" stroke="#a8601e" stroke-width="1.6" stroke-linecap="round"/>' % (x - 6, y + 2, x + 5, y - 2, x + 1, y + 6)
k += '<path d="M104 44l18 6l-14 12z" fill="#ffe46b" %s/><path d="M108 48l8 3l-6 6" %s/>' % (S, S2)
F['karaage'] = svg(140, 90, k)
# 冷ややっこ
k = plate(60, 68, 50, 16, '#cfe3f2')
k += '<path d="M30 40l28-10l34 8v26l-30 10l-32-8z" fill="#fffdf6" %s/><path d="M30 40l32 8l30-10M62 48v26" fill="none" %s/>' % (S, S)
for x, y in [(44, 40), (52, 37), (60, 41), (68, 37), (74, 41)]:
    k += '<circle cx="%d" cy="%d" r="3.2" fill="#7fbf5a" stroke="%s" stroke-width="1.4"/>' % (x, y, B)
k += '<ellipse cx="80" cy="37" rx="6" ry="3.5" fill="#f2b04a" stroke="%s" stroke-width="1.6"/>' % B
k += '<path d="M54 46q4 10 14 8q8 8 18 2" fill="none" stroke="#8a4a26" stroke-width="3" opacity=".55"/>'
F['hiya'] = svg(120, 90, k)
# だし巻きたまご
k = '<rect x="10" y="50" width="110" height="26" rx="6" fill="#f6f1e7" %s/>' % S
for x in (22, 50, 78):
    k += '<rect x="%d" y="26" width="26" height="34" rx="6" fill="#ffd75e" %s/><path d="M%d 34q8-4 12 4q-2 10-8 6q-4-4 0-6" %s/>' % (x, S, x + 7, S2)
k += '<path d="M104 54q-8-14 4-16q10 0 8 14z" fill="#fffdf6" %s/><path d="M106 44l2 2M111 42l1 3" %s/>' % (S, S2)
F['dashi'] = svg(130, 86, k)
# ぎょうざ
k = plate(70, 64, 60, 18)
for i, x in enumerate((30, 62, 94)):
    k += '<path d="M%d 62q2-30 30-30q20 0 22 30z" fill="#fbefd6" %s/>' % (x - 14, S)
    k += '<path d="M%d 61q8 6 26 0" fill="none" stroke="#c9782e" stroke-width="5" opacity=".8"/>' % (x - 12)
    k += ''.join('<path d="M%d %dq3 4 0 8" %s/>' % (x - 4 + j * 7, 36 - (1 if j == 1 else 0), S2) for j in range(3))
k += '<path d="M112 42q10 2 8 12" %s/><ellipse cx="118" cy="48" rx="8" ry="5" fill="#7a4a22" stroke="%s" stroke-width="2"/>' % (S2, B)
F['gyoza'] = svg(140, 86, k)
# チーズ
k = '<path d="M14 64l70-34l24 14v28l-94 0z" fill="#ffd94f" %s/><path d="M14 64l94-20M14 64v8h94" fill="none" %s/>' % (S, S)
for x, y, r in [(58, 60, 5), (82, 56, 4), (36, 66, 3.5), (92, 64, 3)]:
    k += '<circle cx="%d" cy="%d" r="%.1f" fill="#f0b832" stroke="%s" stroke-width="1.6"/>' % (x, y, r, B)
k += '<ellipse cx="66" cy="44" rx="4" ry="3" fill="#f0b832" stroke="%s" stroke-width="1.4"/>' % B
F['cheese'] = svg(120, 84, k)
# お刺身
k = '<path d="M8 66q60 16 122 0l-6 10q-56 10-110 0z" fill="#3b4a5e" %s/>' % S
k += '<path d="M8 66q60 12 122 0" fill="#4d5f78" %s/>' % S
k += '<path d="M90 60q-6-26 16-30q14 8 4 30z" fill="#7fbf5a" %s/><path d="M100 34q0 14 2 24" %s/>' % (S, S2)
for i, x in enumerate((22, 40, 58, 76)):
    col = '#e0525a' if i % 2 == 0 else '#f59a6e'
    k += '<path d="M%d 64q-2-22 10-26q10 0 10 6q0 12-4 22z" fill="%s" %s/>' % (x, col, S)
    if i % 2: k += '<path d="M%d 46l8-2M%d 54l8-2" stroke="#fff" stroke-width="2" opacity=".85"/>' % (x + 4, x + 3)
k += '<path d="M112 62q2-8 8-6q4 4-2 8z" fill="#9ccf5a" %s/>' % S
F['sashi'] = svg(140, 86, k)
D = {}
def glass(x0, x1, top, bot, liq, col, ice=0):
    o = '<path d="M%d %dL%d %dh%dL%d %dz" fill="#eef7fb" fill-opacity=".9" %s/>' % (x0, top, x0 + 3, bot, x1 - x0 - 6, x1, top, S)
    o += '<path d="M%d %dL%d %dh%dL%d %dz" fill="%s" opacity=".9"/>' % (x0 + 1.6, liq, x0 + 4, bot - 1.6, x1 - x0 - 8, x1 - 1.6, liq, col)
    for i in range(ice): o += '<rect x="%d" y="%d" width="13" height="12" rx="3" fill="#fff" fill-opacity=".7" stroke="#9fc3d6" stroke-width="1.5" transform="rotate(%d %d %d)"/>' % (x0 + 6 + i * 11, liq + 4 + (i % 2) * 12, (i * 23) % 40 - 15, x0 + 12 + i * 11, liq + 10)
    o += '<path d="M%d %dv%d" stroke="#fff" stroke-width="3" opacity=".7" stroke-linecap="round"/>' % (x0 + 7, top + 8, (bot - top) * .5)
    return o
# レモンサワー
k = glass(12, 64, 12, 104, 30, '#f6eaa0', 3)
k += '<circle cx="60" cy="18" r="14" fill="#ffe46b" %s/><circle cx="60" cy="18" r="9" fill="#fff6b8" stroke="#e6c23a" stroke-width="1.5"/><path d="M60 9v18M51 18h18M54 12l12 12M66 12l-12 12" stroke="#e6c23a" stroke-width="1.3"/>' % S
D['lemon'] = svg(80, 110, k)
# 梅酒
k = glass(10, 70, 40, 104, 56, '#e0a54a', 2)
k += '<circle cx="46" cy="84" r="11" fill="#c8d65a" %s/><path d="M46 73q3 4 0 8" %s/>' % (S, S2)
D['ume'] = svg(80, 110, k)
# 熱かん
k = '<path d="M30 10h14v8c10 6 14 14 14 26v34c0 10-8 14-21 14s-21-4-21-14V44c0-12 4-20 14-26z" fill="#f1e6cf" %s/>' % S
k += '<path d="M16 58h42v14H16z" fill="#a5463a" opacity=".85"/><path d="M28 64h18" stroke="#fff" stroke-width="2.4" opacity=".8"/>'
k += '<path d="M58 84h22l-3 18h-16z" fill="#f6f1e7" %s/><path d="M60 89h18" stroke="#5a7fa8" stroke-width="3"/>' % S
k += '<path d="M66 74q-4-6 0-12M74 74q-4-6 0-12M38 6q-3-4 0-8" %s/>' % S2
D['kan'] = svg(86, 110, k)
# 黒ビール
k = '<path d="M66 40h10a6 6 0 0 1 6 6v24a6 6 0 0 1-6 6H66" fill="none" %s stroke-width="5"/>' % S.replace('stroke-width="3" ', '')
k += '<rect x="10" y="26" width="58" height="80" rx="8" fill="#eef7fb" fill-opacity=".9" %s/>' % S
k += '<rect x="13" y="40" width="52" height="63" rx="5" fill="#4a2a1a"/>'
k += '<path d="M8 38q0-14 14-12q4-10 16-6q10-8 22 0q12-2 12 10q2 8-6 10H14q-6-2-6-2z" fill="#e8c99a" %s/>' % S
k += '<path d="M20 50v40" stroke="#fff" stroke-width="3" opacity=".35" stroke-linecap="round"/>'
D['kuro'] = svg(90, 110, k)
# ワイン
k = '<path d="M14 12h44q2 34-22 40q-24-6-22-40z" fill="#f1f7fa" fill-opacity=".9" %s/>' % S
k += '<path d="M16 26h40q-2 22-20 25q-18-3-20-25z" fill="#9b2335"/>'
k += '<path d="M36 52v40M20 100q16-10 32 0z" fill="#f1f7fa" %s/>' % S
k += '<path d="M22 18q-2 12 4 20" stroke="#fff" stroke-width="3" opacity=".7" fill="none" stroke-linecap="round"/>'
D['wine'] = svg(72, 110, k)
# 焼酎お湯わり（うめぼし入り）
k = '<path d="M10 38h56l-6 56q-2 10-12 10H28q-10 0-12-10z" fill="#f3ead8" %s/>' % S
k += '<path d="M14 60q24 8 48 0" stroke="#8a5a36" stroke-width="5" opacity=".6" fill="none"/>'
k += '<ellipse cx="38" cy="38" rx="28" ry="6" fill="#fdf6e6" %s/><circle cx="40" cy="38" r="6" fill="#d9434a" stroke="%s" stroke-width="2"/>' % (S, B)
k += '<path d="M26 26q-4-6 0-12M38 24q-4-6 0-12M50 26q-4-6 0-12" %s/>' % S2
D['shochu'] = svg(76, 110, k)
for n, s in F.items(): open(os.path.join(OUT, 'food', n + '.svg'), 'w').write(s)
for n, s in D.items(): open(os.path.join(OUT, 'drinks', n + '.svg'), 'w').write(s)
print('items', len(F), len(D))
