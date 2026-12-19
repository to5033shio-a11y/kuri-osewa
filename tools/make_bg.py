# 背景（時間帯4×季節4）と天気の効果素材を作る
# 使い方: python tools/make_bg.py  → src/assets/backgrounds, src/assets/effects に書き出す
import os, random, math
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG = os.path.join(ROOT, 'src/assets/backgrounds'); FX = os.path.join(ROOT, 'src/assets/effects')
os.makedirs(BG, exist_ok=True); os.makedirs(FX, exist_ok=True)

def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def mix(a, b, t):
    A, B = hx(a), hx(b); return '#%02x%02x%02x' % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))

SEASON = {
 'spring': dict(hill='#c3e2ad', far='#a9d596', crown='#93cb7d', bo='#55803f', hi='#b8e3a2', g1='#c6e69a', g2='#b4da86', g3='#d4edb0', bark='#9a6a3e', bk='#5f3d20', path='#ecdcae', pe='#cdb67c', rock='#c2bbae', ro='#7a7266', big='#f6c8d6', bigo='#c4889a', bighi='#fbdde6'),
 'summer': dict(hill='#aed592', far='#8fc47c', crown='#79b866', bo='#46703a', hi='#9ad186', g1='#b6dd86', g2='#a3cf72', g3='#c6e59a', bark='#916139', bk='#5a3a1e', path='#e9d7a5', pe='#c9b075', rock='#bdb6a9', ro='#756d61', big='#79b866', bigo='#46703a', bighi='#9ad186'),
 'autumn': dict(hill='#d9c78e', far='#dcb06a', crown='#e7b35d', bo='#94622c', hi='#f2cc7e', g1='#d8d390', g2='#cac37e', g3='#e4dea4', bark='#8d5d36', bk='#57381c', path='#e8d4a0', pe='#c4a86e', rock='#c0b8aa', ro='#776e62', big='#e2833f', bigo='#9c4f22', bighi='#efa765'),
 'winter': dict(hill='#e3ecf2', far='#a3bcae', crown='#87ab93', bo='#4d6f58', hi='#a1bfac', g1='#eef4f8', g2='#e1e9f1', g3='#f8fbfd', bark='#8a6243', bk='#56391f', path='#e2e8ee', pe='#c6d0da', rock='#c4c6c8', ro='#7c8086', big='#87ab93', bigo='#4d6f58', bighi='#a1bfac'),
}
TIME = {
 'morning': dict(t=[('#fff1df', .14)], sky=[(0, '#a8d6ff'), (.62, '#ffe8d2'), (1, '#ffd8b8')]),
 'day':     dict(t=[], sky=[(0, '#7fc0ff'), (1, '#dcf1ff')]),
 'evening': dict(t=[('#ff8a4a', .24), ('#5b3b55', .14)], sky=[(0, '#6f68a9'), (.45, '#ff9c6c'), (1, '#ffd28c')]),
 'night':   dict(t=[('#151d48', .62)], sky=[(0, '#10163d'), (1, '#34417c')]),
}
WSKY = {'morning': [(0, '#b9d7f0'), (.62, '#f3e7de'), (1, '#f6dccb')], 'day': [(0, '#a6c9e8'), (1, '#eaf3fa')]}

def build(tm, se, spot='home'):
    P = SEASON[se]; T = TIME[tm]
    def C(k, c=None):
        c = c or P[k]
        for tc, a in T['t']: c = mix(c, tc, a)
        return c
    sky = WSKY.get(tm, T['sky']) if se == 'winter' else T['sky']
    skyb = sky[-1][1]
    rnd = random.Random(7)
    o = []
    A = o.append
    A('<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1">' + ''.join('<stop offset="%s" stop-color="%s"/>' % s for s in sky) + '</linearGradient>'
      '<radialGradient id="gl"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
      '<radialGradient id="vg" cx=".5" cy=".55" r=".75"><stop offset=".6" stop-color="#050820" stop-opacity="0"/><stop offset="1" stop-color="#050820" stop-opacity=".35"/></radialGradient></defs>')
    A('<rect width="400" height="300" fill="url(#sk)"/>')
    # 太陽・月・星
    if tm == 'night':
        for i in range(34):
            x, y, r = rnd.uniform(4, 396), rnd.uniform(4, 150), rnd.choice([.8, 1, 1.2, 1.5])
            A('<circle cx="%.1f" cy="%.1f" r="%s" fill="#fff" opacity="%.2f"/>' % (x, y, r, rnd.uniform(.5, 1)))
        for x, y in [(70, 30), (168, 62), (340, 96)]:
            A('<path d="M%d %dl1.6 4.4 4.4 1.6-4.4 1.6-1.6 4.4-1.6-4.4-4.4-1.6 4.4-1.6z" fill="#fff8d6"/>' % (x, y - 6))
        A('<circle cx="252" cy="46" r="40" fill="url(#gl)" opacity=".22"/><circle cx="252" cy="46" r="17" fill="#fff2b8"/><circle cx="246" cy="42" r="3.4" fill="#f1e19c"/><circle cx="257" cy="52" r="2.4" fill="#f1e19c"/>')
    elif tm == 'evening':
        A('<circle cx="300" cy="152" r="70" fill="url(#gl)" opacity=".35"/><circle cx="300" cy="152" r="28" fill="#ff8f45"/>')
    elif tm == 'morning':
        A('<circle cx="268" cy="118" r="52" fill="url(#gl)" opacity=".5"/><circle cx="268" cy="118" r="16" fill="#fff3c4"/>')
    else:
        A('<circle cx="250" cy="40" r="44" fill="url(#gl)" opacity=".45"/><circle cx="250" cy="40" r="15" fill="#ffd84f"/>')
    if spot == 'home':
        # 遠くの丘となだらかな木立
        A('<path d="M0 176C40 150 90 146 130 164C170 140 230 136 270 158C310 144 360 142 400 160V230H0Z" fill="%s"/>' % mix(C('hill'), skyb, .35))
        far = mix(C('far'), skyb, .22); fo = mix(C('bo'), skyb, .3)
        bumps = []; x = -14
        while x < 414:
            r = rnd.uniform(13, 21); bumps.append((x, 192 - r * .35, r)); x += r * 1.25
        A('<g fill="%s" stroke="%s" stroke-width="3">%s</g>' % (fo, fo, ''.join('<circle cx="%.1f" cy="%.1f" r="%.1f"/>' % b for b in bumps)) + '<rect x="0" y="190" width="400" height="30" fill="%s"/>' % far)
        A('<g fill="%s">%s</g>' % (far, ''.join('<circle cx="%.1f" cy="%.1f" r="%.1f"/>' % b for b in bumps)))
        if se == 'winter':
            A('<g fill="%s">%s</g>' % (C('g3', '#fbfdff'), ''.join('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (bx, by - r * .7, r * .62, r * .3) for bx, by, r in bumps)))
        # 木
        def trunk(x, ty, by, w):
            return ('<path d="M%.1f %.1fL%.1f %.1fQ%.1f %.1f %.1f %.1fH%.1fQ%.1f %.1f %.1f %.1fL%.1f %.1fZ" fill="%s" stroke="%s" stroke-width="2.2" stroke-linejoin="round"/>'
                    % (x - w / 2, ty, x - w * .58, by - 9, x - w * .7, by - 1, x - w * 1.05, by + 1, x + w * 1.05, x + w * .7, by - 1, x + w * .58, by - 9, x + w / 2, ty, C('bark'), C('bk'))
                    + '<path d="M%.1f %.1fv%.1fM%.1f %.1fv%.1f" stroke="%s" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>' % (x - w * .15, by - 34, 16, x + w * .2, by - 22, 12, C('bk')))
        def crown(cx, cy, R, fill, ol, hi, snow):
            cl = [(0, 0, 1), (-.62, .25, .62), (.62, .22, .66), (-.32, -.46, .6), (.36, -.42, .58), (0, .46, .62)]
            cs = [(cx + dx * R, cy + dy * R, s * R) for dx, dy, s in cl]
            s = '<g stroke="%s" stroke-width="4.5" fill="%s">%s</g>' % (ol, ol, ''.join('<circle cx="%.1f" cy="%.1f" r="%.1f"/>' % c for c in cs))
            s += '<g fill="%s">%s</g>' % (fill, ''.join('<circle cx="%.1f" cy="%.1f" r="%.1f"/>' % c for c in cs))
            s += '<g fill="%s" opacity=".75">%s</g>' % (hi, ''.join('<circle cx="%.1f" cy="%.1f" r="%.1f"/>' % (x - r * .28, y - r * .3, r * .32) for x, y, r in cs[3:5] + cs[1:2]))
            s += '<g fill="none" stroke="%s" stroke-width="1.5" stroke-linecap="round" opacity=".5">%s</g>' % (ol, ''.join('<path d="M%.1f %.1fq3 3 6 0"/>' % (x + r * .1, y + r * .25) for x, y, r in cs[1:3] + cs[5:]))
            if snow:
                s += '<g fill="%s">%s</g>' % (C('g3', '#fbfdff'), ''.join('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (x, y - r * .7, r * .72, r * .32) for x, y, r in cs[3:5] + cs[1:3]))
            return s
        sn = se == 'winter'
        A(trunk(92, 120, 214, 11)); A(crown(92, 108, 28, C('crown'), C('bo'), C('hi'), sn))
        A(trunk(28, 66, 216, 20)); A(crown(26, 62, 50, C('big'), C('bigo'), C('bighi'), sn))
        A(trunk(370, 70, 216, 20)); A(crown(372, 60, 52, C('crown') if se != 'autumn' else C('crown', '#e9b552'), C('bo'), C('hi'), sn))
        # 手前のしげみ
        def bush(cs):
            s = '<g stroke="%s" stroke-width="4" fill="%s">%s</g>' % (C('bo'), C('bo'), ''.join('<circle cx="%d" cy="%d" r="%d"/>' % c for c in cs))
            s += '<g fill="%s">%s</g>' % (C('crown'), ''.join('<circle cx="%d" cy="%d" r="%d"/>' % c for c in cs))
            if sn: s += '<g fill="%s">%s</g>' % (C('g3', '#fbfdff'), ''.join('<ellipse cx="%d" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (x, y - r * .66, r * .7, r * .3) for x, y, r in cs))
            return s
        A(bush([(46, 210, 16), (66, 204, 20), (88, 212, 14)])); A(bush([(318, 210, 14), (338, 203, 19), (358, 210, 15)]))
        # 地面
        A('<path d="M0 210Q100 202 200 208T400 206V300H0Z" fill="%s"/>' % C('g1'))
        A('<ellipse cx="300" cy="248" rx="120" ry="16" fill="%s" opacity=".6"/><ellipse cx="60" cy="282" rx="110" ry="14" fill="%s" opacity=".5"/>' % (C('g3'), C('g3')))
        A('<path d="M0 270Q120 263 220 271T400 267V300H0Z" fill="%s"/>' % C('g2'))
        # 小道
        A('<path d="M38 300C70 270 120 252 160 238C186 229 204 220 212 208L222 208C220 222 206 238 186 252C160 270 150 284 150 300Z" fill="%s" stroke="%s" stroke-width="1.6"/>' % (C('path'), C('pe')))
        if sn:
            A('<g fill="%s">%s</g>' % (C('pe'), ''.join('<ellipse cx="%.1f" cy="%.1f" rx="2.2" ry="1.4"/>' % (x, y) for x, y in [(96, 284), (108, 276), (126, 266), (140, 258), (158, 248), (172, 242), (188, 232), (198, 226)])))
        # 岩
        def rock(x, y, s):
            return ('<path d="M%.1f %.1fQ%.1f %.1f %.1f %.1fQ%.1f %.1f %.1f %.1fQ%.1f %.1f %.1f %.1fZ" fill="%s" stroke="%s" stroke-width="2"/>'
                    % (x - 16 * s, y, x - 14 * s, y - 15 * s, x, y - 15 * s, x + 15 * s, y - 15 * s, x + 17 * s, y, x, y + 3 * s, x - 16 * s, y, C('rock'), C('ro'))
                    + '<path d="M%.1f %.1fq4-5 9-5" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" opacity=".5"/>' % (x - 8 * s, y - 7 * s)
                    + ('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (x, y - 13 * s, 12 * s, 4 * s, C('g3', '#fbfdff')) if sn else ''))
        A(rock(128, 232, .8)); A(rock(382, 262, 1.15)); A(rock(20, 250, .7))
        # 草・花・落ち葉
        tufts = []
        for i in range(26):
            x, y = rnd.uniform(6, 394), rnd.uniform(216, 296)
            tufts.append('<path d="M%.1f %.1fl2.5-6 2.5 6M%.1f %.1fl1.6-4" />' % (x, y, x + 5, y))
        if not sn: A('<g stroke="%s" stroke-width="1.8" fill="none" stroke-linecap="round" opacity=".6">%s</g>' % (C('bo'), ''.join(tufts)))
        nfl = {'spring': 24, 'summer': 9, 'autumn': 0, 'winter': 0}[se]
        for i in range(nfl):
            x, y = rnd.uniform(8, 392), rnd.uniform(218, 296)
            col = rnd.choice(['#ffffff', '#f7b6c8', '#ffe27a'] if se == 'spring' else ['#ffffff', '#ffe27a'])
            A('<g transform="translate(%.1f %.1f)">' % (x, y) + ''.join('<circle cx="%.2f" cy="%.2f" r="1.9" fill="%s"/>' % (2.2 * math.cos(a * 1.2566), 2.2 * math.sin(a * 1.2566), C('', col)) for a in range(5)) + '<circle r="1.2" fill="%s"/></g>' % C('', '#f2b632'))
        if se == 'autumn':
            for i in range(20):
                x, y = rnd.uniform(8, 392), rnd.uniform(216, 296)
                A('<ellipse cx="%.1f" cy="%.1f" rx="3.6" ry="1.8" transform="rotate(%d %.1f %.1f)" fill="%s"/>' % (x, y, rnd.randint(0, 180), x, y, C('', rnd.choice(['#e8833a', '#d9552b', '#e6b33c']))))
        if tm == 'morning' and not sn:
            for i in range(16):
                x, y = rnd.uniform(8, 392), rnd.uniform(214, 290)
                A('<path d="M%.1f %.1fl1 2.6 2.6 1-2.6 1-1 2.6-1-2.6-2.6-1 2.6-1z" fill="#fff" opacity=".9"/>' % (x, y - 3.6))
            A('<linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".32"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><rect y="170" width="400" height="56" fill="url(#mist)"/>')
    else:
        spot_scene(spot, A, C, P, tm, se, skyb)
    if tm == 'night': A('<rect width="400" height="300" fill="url(#vg)"/>')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" width="800" height="600">' + ''.join(o) + '</svg>'

from make_spots import spot_scene, SPOTS
for tm in TIME:
    for se in SEASON:
        open(os.path.join(BG, '%s-%s.svg' % (tm, se)), 'w').write(build(tm, se))
        for sp in SPOTS:
            open(os.path.join(BG, '%s-%s-%s.svg' % (sp, tm, se)), 'w').write(build(tm, se, sp))

def svg(vb, body): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s">%s</svg>' % (vb, body)
FXS = {
 'cloud1': svg('0 0 120 60', '<g fill="#fff" stroke="#cfe0ee" stroke-width="2"><path d="M18 50C4 50 4 32 18 32C18 18 38 14 46 24C52 8 80 8 84 26C98 20 112 30 106 42C116 46 110 52 102 52Z"/></g>'),
 'cloud2': svg('0 0 80 40', '<path d="M12 34C2 34 3 22 12 22C13 12 28 10 33 18C38 7 58 8 60 20C70 17 78 26 72 34Z" fill="#fff" stroke="#cfe0ee" stroke-width="2"/>'),
 'cloud-gray': svg('0 0 120 60', '<path d="M18 50C4 50 4 32 18 32C18 18 38 14 46 24C52 8 80 8 84 26C98 20 112 30 106 42C116 46 110 52 102 52Z" fill="#c3cbd4" stroke="#98a3ae" stroke-width="2"/>'),
 'raindrop': svg('0 0 6 24', '<path d="M4 1L2 23" stroke="#dcecf8" stroke-width="2" stroke-linecap="round" opacity=".85"/>'),
 'snowflake': svg('0 0 10 10', '<circle cx="5" cy="5" r="3.6" fill="#fff"/>'),
 'petal': svg('0 0 10 10', '<path d="M5 1C8 1 9 5 5 9C1 5 2 1 5 1Z" fill="#f9c4d2"/>'),
 'leaf': svg('0 0 12 12', '<path d="M6 1C10 3 10 9 6 11C2 9 2 3 6 1Z" fill="#e8833a"/><path d="M6 2V10" stroke="#b5591f" stroke-width=".8"/>'),
 'sparkle': svg('0 0 12 12', '<path d="M6 0l1.6 4.4 4.4 1.6-4.4 1.6L6 12l-1.6-4.4L0 6l4.4-1.6z" fill="#fff8d6"/>'),
 'firefly': svg('0 0 16 16', '<circle cx="8" cy="8" r="7" fill="#fff38a" opacity=".35"/><circle cx="8" cy="8" r="2.2" fill="#fff38a"/>'),
}
for k, v in FXS.items(): open(os.path.join(FX, k + '.svg'), 'w').write(v)
print('backgrounds', len(os.listdir(BG)), 'effects', len(FXS))
