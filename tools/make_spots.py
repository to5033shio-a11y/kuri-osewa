# おさんぽで見つかる場所の背景（make_bg.py から よばれる）
# spot_scene(spot, A, C, P, tm, se, skyb): 空・太陽/月は make_bg.py が描いたあとに、景色をかさねる
import random, math

SPOTS = ['river', 'flower', 'forest', 'camp']

def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def mix(a, b, t):
    A, B = hx(a), hx(b); return '#%02x%02x%02x' % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))

def spot_scene(spot, A, C, P, tm, se, skyb):
    rnd = random.Random({'river': 11, 'flower': 23, 'forest': 37, 'camp': 51}[spot])
    sn = se == 'winter'
    SNOW = C('g3', '#fbfdff')

    def circles(cs): return ''.join('<circle cx="%.1f" cy="%.1f" r="%.1f"/>' % c for c in cs)

    def crown(cx, cy, R, fill=None, ol=None, hi=None):
        fill = fill or C('crown'); ol = ol or C('bo'); hi = hi or C('hi')
        cl = [(0, 0, 1), (-.62, .25, .62), (.62, .22, .66), (-.32, -.46, .6), (.36, -.42, .58), (0, .46, .62)]
        cs = [(cx + dx * R, cy + dy * R, s * R) for dx, dy, s in cl]
        s = '<g stroke="%s" stroke-width="4" fill="%s">%s</g>' % (ol, ol, circles(cs))
        s += '<g fill="%s">%s</g>' % (fill, circles(cs))
        s += '<g fill="%s" opacity=".7">%s</g>' % (hi, circles([(x - r * .28, y - r * .3, r * .32) for x, y, r in cs[3:5] + cs[1:2]]))
        if sn: s += '<g fill="%s">%s</g>' % (SNOW, ''.join('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (x, y - r * .7, r * .72, r * .32) for x, y, r in cs[3:5] + cs[1:3]))
        return s

    def trunk(x, ty, by, w):
        return ('<path d="M%.1f %.1fL%.1f %.1fQ%.1f %.1f %.1f %.1fH%.1fQ%.1f %.1f %.1f %.1fL%.1f %.1fZ" fill="%s" stroke="%s" stroke-width="2.2" stroke-linejoin="round"/>'
                % (x - w / 2, ty, x - w * .58, by - 9, x - w * .7, by - 1, x - w * 1.05, by + 1, x + w * 1.05, x + w * .7, by - 1, x + w * .58, by - 9, x + w / 2, ty, C('bark'), C('bk')))

    def pine(x, by, h, col=None, ol=None):
        col = col or C('crown'); ol = ol or C('bo'); w = h * .42; s = ''
        s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s" stroke-width="1.6"/>' % (x - h * .05, by - h * .18, h * .1, h * .18, C('bark'), C('bk'))
        for i, (t, b, ww) in enumerate([(0, .42, .55), (.22, .66, .8), (.44, .86, 1)]):
            s += '<path d="M%.1f %.1fL%.1f %.1fQ%.1f %.1f %.1f %.1fZ" fill="%s" stroke="%s" stroke-width="2" stroke-linejoin="round"/>' % (
                x, by - h + t * h, x + w * ww, by - h + b * h, x, by - h + b * h + 4, x - w * ww, by - h + b * h, col, ol)
            if sn: s += '<path d="M%.1f %.1fL%.1f %.1fQ%.1f %.1f %.1f %.1fZ" fill="%s"/>' % (x, by - h + t * h + 1, x + w * ww * .45, by - h + (t + (b - t) * .45) * h, x, by - h + (t + (b - t) * .5) * h, x - w * ww * .45, by - h + (t + (b - t) * .45) * h, SNOW)
        return s

    def bush(cs):
        s = '<g stroke="%s" stroke-width="4" fill="%s">%s</g>' % (C('bo'), C('bo'), circles(cs))
        s += '<g fill="%s">%s</g>' % (C('crown'), circles(cs))
        if sn: s += '<g fill="%s">%s</g>' % (SNOW, ''.join('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (x, y - r * .66, r * .7, r * .3) for x, y, r in cs))
        return s

    def stone(x, y, s, wet=False):
        col = C('rock'); return ('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="1.8"/>' % (x, y, 9 * s, 5 * s, col, C('ro'))
                                 + '<path d="M%.1f %.1fq3-2 6-2" stroke="#fff" stroke-width="1.4" fill="none" stroke-linecap="round" opacity=".55"/>' % (x - 5 * s, y - 2 * s)
                                 + ('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (x, y - 3 * s, 7 * s, 2.4 * s, SNOW) if sn else ''))

    def flower(x, y, col, r=1.9):
        return '<g transform="translate(%.1f %.1f)">' % (x, y) + ''.join('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>' % (r * 1.15 * math.cos(a * 1.2566), r * 1.15 * math.sin(a * 1.2566), r, C('', col)) for a in range(5)) + '<circle r="%.2f" fill="%s"/></g>' % (r * .65, C('', '#f2b632'))

    def tufts(n, y0, y1, op=.55):
        t = []
        for i in range(n):
            x, y = rnd.uniform(6, 394), rnd.uniform(y0, y1)
            t.append('<path d="M%.1f %.1fl2.5-6 2.5 6M%.1f %.1fl1.6-4"/>' % (x, y, x + 5, y))
        if not sn: A('<g stroke="%s" stroke-width="1.8" fill="none" stroke-linecap="round" opacity="%s">%s</g>' % (C('bo'), op, ''.join(t)))

    def far_hills(y=176, fade=.35, trees=True):
        A('<path d="M0 %dC40 %d 90 %d 130 %dC170 %d 230 %d 270 %dC310 %d 360 %d 400 %dV240H0Z" fill="%s"/>' % (y, y - 26, y - 30, y - 12, y - 36, y - 40, y - 18, y - 32, y - 34, y - 16, mix(C('hill'), skyb, fade)))
        if trees:
            far = mix(C('far'), skyb, .22); fo = mix(C('bo'), skyb, .3); bumps = []; x = -14
            while x < 414:
                r = rnd.uniform(11, 18); bumps.append((x, y + 14 - r * .35, r)); x += r * 1.3
            A('<g fill="%s" stroke="%s" stroke-width="3">%s</g>' % (far, fo, circles(bumps)) + '<rect x="0" y="%d" width="400" height="40" fill="%s"/>' % (y + 12, far))
            if sn: A('<g fill="%s">%s</g>' % (SNOW, ''.join('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (bx, by - r * .7, r * .62, r * .3) for bx, by, r in bumps)))

    water = {'spring': '#8fd0ec', 'summer': '#7cc6ea', 'autumn': '#8dbfd6', 'winter': '#a9cde4'}[se]
    wdeep = {'spring': '#6ab7dc', 'summer': '#58acd8', 'autumn': '#6aa5c2', 'winter': '#86b4d2'}[se]

    if spot == 'river':
        far_hills(170)
        # むこう岸
        A('<path d="M0 196Q100 188 200 194T400 190V230H0Z" fill="%s"/>' % C('g1'))
        A(bush([(30, 196, 13), (48, 191, 16), (66, 197, 12)])); A(bush([(250, 192, 11), (266, 187, 14), (282, 193, 11)]))
        A(trunk(140, 120, 200, 10)); A(crown(140, 110, 26))
        A(trunk(350, 112, 198, 12)); A(crown(352, 100, 32))
        # 川
        A('<path d="M0 214Q60 204 130 210T260 206T400 210V238Q330 246 250 238T120 244T0 240Z" fill="%s" stroke="%s" stroke-width="2"/>' % (C('', water), C('', wdeep)))
        A('<path d="M0 230Q70 236 140 232T280 230T400 232V238Q330 246 250 238T120 244T0 240Z" fill="%s" opacity=".55"/>' % C('', wdeep))
        wl = ''.join('<path d="M%.1f %.1fq6-3 12 0q6 3 12 0"/>' % (rnd.uniform(0, 380), rnd.uniform(212, 236)) for i in range(16))
        A('<g stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round" opacity="%s">%s</g>' % ('.35' if tm == 'night' else '.7', wl))
        if sn: A('<g fill="#f4f9fc" opacity=".9"><path d="M0 214Q60 204 130 210L120 218Q60 214 0 222Z"/><path d="M290 208Q350 206 400 210V220Q350 216 296 216Z"/></g>')
        if tm == 'night': A('<g fill="#fff2b8" opacity=".55"><ellipse cx="252" cy="216" rx="14" ry="2.2"/><ellipse cx="250" cy="224" rx="9" ry="1.8"/><ellipse cx="254" cy="232" rx="6" ry="1.4"/></g>')
        if tm == 'evening': A('<g fill="#ffb070" opacity=".6"><ellipse cx="300" cy="218" rx="18" ry="2.4"/><ellipse cx="298" cy="228" rx="11" ry="2"/></g>')
        for x, y, s in [(40, 226, .9), (96, 232, .7), (178, 220, .6), (330, 228, .85), (372, 220, .6)]: A(stone(x, y, s))
        # 小さな橋
        A('<path d="M300 212Q330 192 362 208" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/><path d="M300 212Q330 192 362 208" fill="none" stroke="%s" stroke-width="3.5" stroke-linecap="round"/>' % (C('bk'), C('bark')))
        A('<g stroke="%s" stroke-width="2.4" stroke-linecap="round"><path d="M306 206v-12M330 198v-12M356 204v-12"/><path d="M306 194Q330 182 356 192" fill="none"/></g>' % C('bk'))
        # 手前の岸
        A('<path d="M0 240Q120 232 220 240T400 236V300H0Z" fill="%s"/>' % C('g1'))
        A('<path d="M0 276Q120 268 220 276T400 272V300H0Z" fill="%s"/>' % C('g2'))
        # あし（がま）
        if not sn:
            for x in [14, 22, 30, 372, 382, 390]:
                h = rnd.uniform(26, 40)
                A('<path d="M%.1f 246q-2 -%.1f 1 -%.1f" stroke="%s" stroke-width="2" fill="none"/>' % (x, h * .5, h, C('bo')))
                if se in ('summer', 'autumn'): A('<rect x="%.1f" y="%.1f" width="4" height="10" rx="2" fill="%s"/>' % (x - 1, 246 - h - 4, C('', '#8a5a33')))
        tufts(20, 244, 296)
        if se == 'spring':
            for i in range(10): A(flower(rnd.uniform(10, 390), rnd.uniform(250, 296), rnd.choice(['#ffffff', '#f7b6c8', '#ffe27a'])))

    elif spot == 'flower':
        A('<path d="M0 178L40 160L70 170L110 146L150 166L190 152L230 170V240H0Z" fill="%s"/>' % mix(C('', '#9fb9d6'), skyb, .45))
        A('<path d="M200 182L250 150L285 166L330 140L370 160L400 150V240H200Z" fill="%s"/>' % mix(C('', '#aac2dc'), skyb, .5))
        far_hills(190, .3, trees=False)
        # 大きな丘
        A('<path d="M0 226Q90 176 210 186T400 196V300H0Z" fill="%s"/>' % C('g1'))
        A('<path d="M0 262Q110 236 230 246T400 240V300H0Z" fill="%s"/>' % C('g2'))
        # 丘の上の一本木
        A(trunk(318, 132, 196, 14)); A(crown(318, 112, 40, C('big') if se in ('spring', 'autumn') else None, C('bigo') if se in ('spring', 'autumn') else None, C('bighi') if se in ('spring', 'autumn') else None))
        # 花・すすき・雪
        if se == 'spring':
            for i in range(130):
                x = rnd.uniform(4, 396); y = rnd.uniform(max(190, 230 - x * .12), 298)
                A(flower(x, y, rnd.choice(['#ffffff', '#f7b6c8', '#ffe27a', '#f9a7c0', '#c9b6f2']), 1.5 + (y - 190) / 60))
        elif se == 'summer':
            for i in range(40):
                x = rnd.uniform(4, 396); y = rnd.uniform(200, 296); r = 2.2 + (y - 200) / 34
                A('<path d="M%.1f %.1fv%.1f" stroke="%s" stroke-width="1.6"/>' % (x, y, r * 3, C('bo')))
                A('<g transform="translate(%.1f %.1f)">%s<circle r="%.1f" fill="%s"/></g>' % (x, y, ''.join('<ellipse cx="%.2f" cy="%.2f" rx="%.2f" ry="%.2f" transform="rotate(%d %.2f %.2f)" fill="%s"/>' % (r * math.cos(a * .785), r * math.sin(a * .785), r * .55, r * .28, a * 45, r * math.cos(a * .785), r * math.sin(a * .785), C('', '#ffcf3a')) for a in range(8)), r * .6, C('', '#8a5a2b')))
        elif se == 'autumn':
            for i in range(60):
                x = rnd.uniform(4, 396); y = rnd.uniform(200, 296)
                A(flower(x, y, rnd.choice(['#f7b6c8', '#ffffff', '#e889b0']), 1.4 + (y - 200) / 70))
            for i in range(14):
                x = rnd.uniform(4, 396); y = rnd.uniform(214, 290); h = 18 + (y - 214) / 3
                A('<path d="M%.1f %.1fq2 -%.1f 6 -%.1f" stroke="%s" stroke-width="1.6" fill="none"/><path d="M%.1f %.1fq4 2 7 6" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round" opacity=".9"/>' % (x, y, h * .6, h, C('bo'), x + 5, y - h, C('', '#e9d8b0')))
        if sn:
            A(bush([(40, 236, 13), (58, 230, 17), (76, 237, 12)])); A(bush([(352, 246, 12), (368, 240, 15), (384, 246, 11)]))
            A('<g stroke="%s" stroke-width="2"><circle cx="96" cy="266" r="13" fill="%s"/><circle cx="96" cy="246" r="9" fill="%s"/></g>' % (C('', '#9fb2c4'), SNOW, SNOW))
            A('<g fill="%s"><circle cx="93" cy="244" r="1.3"/><circle cx="99" cy="244" r="1.3"/></g><path d="M94 249q2 1.5 4 0" stroke="%s" stroke-width="1.2" fill="none"/><path d="M86 238h20l-3-6h-14z" fill="%s"/>' % (C('', '#3a3a44'), C('', '#3a3a44'), C('', '#c94a4a')))
        tufts(18, 224, 296, .45)
        if tm == 'morning' and not sn:
            for i in range(12):
                x, y = rnd.uniform(8, 392), rnd.uniform(210, 290)
                A('<path d="M%.1f %.1fl1 2.6 2.6 1-2.6 1-1 2.6-1-2.6-2.6-1 2.6-1z" fill="#fff" opacity=".9"/>' % (x, y - 3.6))

    elif spot == 'forest':
        dark = {'morning': .12, 'day': .1, 'evening': .2, 'night': .3}[tm]
        A('<rect y="120" width="400" height="120" fill="%s"/>' % mix(C('far'), '#203020', .25 + dark))
        # おくの木
        for x in range(-10, 420, 34):
            w = rnd.uniform(8, 12); A('<rect x="%.1f" y="60" width="%.1f" height="160" fill="%s"/>' % (x + rnd.uniform(-6, 6), w, mix(C('bark'), '#203020', .45)))
        # 上の葉っぱ（天井）
        cs = [(x, rnd.uniform(-6, 40), rnd.uniform(30, 46)) for x in range(-20, 430, 36)]
        A('<g fill="%s" stroke="%s" stroke-width="4">%s</g>' % (mix(C('crown'), '#203020', .3), mix(C('bo'), '#203020', .3), circles(cs)))
        A('<g fill="%s">%s</g>' % (mix(C('crown'), '#203020', .3), circles(cs)))
        if sn: A('<g fill="%s">%s</g>' % (SNOW, ''.join('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (x, y - r * .6, r * .7, r * .3) for x, y, r in cs)))
        # 木もれ日
        if tm in ('morning', 'day'):
            A('<g fill="#fffbe0" opacity=".22"><path d="M150 40L190 40L236 240L170 240Z"/><path d="M250 50L270 50L320 240L280 240Z"/><path d="M80 50L96 50L120 240L84 240Z"/></g>')
        # 手前の太い木
        A(trunk(30, 40, 232, 30)); A(trunk(372, 30, 230, 34))
        A(crown(30, 34, 46)); A(crown(374, 26, 50))
        # 地面と小道
        A('<path d="M0 214Q100 206 200 212T400 210V300H0Z" fill="%s"/>' % mix(C('g1'), '#2a3a2a', .12 + dark * .5))
        A('<path d="M150 300C160 268 182 238 194 214L210 214C222 238 244 268 262 300Z" fill="%s" stroke="%s" stroke-width="1.6"/>' % (C('path'), C('pe')))
        A('<path d="M0 278Q120 270 220 278T400 274V300H0Z" fill="%s" opacity=".7"/>' % C('g2'))
        A(bush([(62, 220, 14), (82, 214, 18), (100, 221, 12)])); A(bush([(300, 218, 13), (318, 212, 17), (336, 219, 12)]))
        if se == 'autumn' or se == 'summer':
            for x, y in [(110, 250), (122, 254), (292, 248), (90, 268)]:
                A('<path d="M%d %dh6v-5h-6z" fill="#f6ecd8"/><path d="M%d %dq6-9 12 0z" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x - 3, y, x - 6, y - 5, C('', '#d9552b' if se == 'autumn' else '#c98a4a'), C('', '#8a3a1a')))
        if se == 'autumn':
            for i in range(30):
                x, y = rnd.uniform(8, 392), rnd.uniform(216, 296)
                A('<ellipse cx="%.1f" cy="%.1f" rx="3.6" ry="1.8" transform="rotate(%d %.1f %.1f)" fill="%s"/>' % (x, y, rnd.randint(0, 180), x, y, C('', rnd.choice(['#e8833a', '#d9552b', '#e6b33c']))))
        if se == 'spring':
            for i in range(14): A(flower(rnd.uniform(10, 390), rnd.uniform(230, 296), rnd.choice(['#ffffff', '#c9b6f2', '#ffe27a']), 1.6))
        tufts(16, 222, 296, .5)

    elif spot == 'camp':
        # 山
        mt = mix(C('', '#8aa0c0'), skyb, .25); mt2 = mix(C('', '#7a92b4'), skyb, .15)
        A('<path d="M-20 200L70 96Q80 86 90 96L170 180L230 120Q240 110 250 120L330 190L360 160Q368 152 376 160L430 210V240H-20Z" fill="%s" stroke="%s" stroke-width="2" stroke-linejoin="round"/>' % (mt, mix(mt, '#203040', .25)))
        A('<path d="M57 111L70 96Q80 86 90 96L104 112L94 108L86 116L78 106L68 116Z" fill="%s"/><path d="M219 131L230 120Q240 110 250 120L262 132L252 128L245 136L238 126L228 134Z" fill="%s"/>' % (SNOW if sn else C('', '#f4f8fb'), SNOW if sn else C('', '#f4f8fb')))
        A('<path d="M-20 214L60 170L120 200L200 168L280 206L340 180L430 214V240H-20Z" fill="%s"/>' % mt2)
        # みずうみ
        A('<path d="M0 206Q200 198 400 206V222Q200 230 0 222Z" fill="%s" stroke="%s" stroke-width="1.6"/>' % (C('', water), C('', wdeep)))
        A('<g stroke="#fff" stroke-width="1.4" opacity=".6" stroke-linecap="round"><path d="M40 212h18M120 216h26M250 212h20M320 218h24"/></g>')
        if tm == 'night': A('<ellipse cx="252" cy="214" rx="12" ry="2" fill="#fff2b8" opacity=".6"/>')
        # 地面
        A('<path d="M0 222Q100 214 200 220T400 218V300H0Z" fill="%s"/>' % C('g1'))
        A('<path d="M0 276Q120 268 220 276T400 272V300H0Z" fill="%s"/>' % C('g2'))
        # まつの木
        for x, by, h in [(20, 226, 92), (52, 222, 70), (360, 224, 96), (392, 228, 74), (330, 218, 56)]: A(pine(x, by, h))
        # たき火あと
        A('<g><ellipse cx="78" cy="252" rx="22" ry="7" fill="%s" opacity=".5"/>' % C('ro') + ''.join(stone(78 + 18 * math.cos(a), 252 + 6 * math.sin(a), .45) for a in [i * .785 for i in range(8)]) + '</g>')
        A('<path d="M66 252l24-6M70 246l20 8" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % C('bark'))
        if tm in ('evening', 'night'):
            A('<circle cx="78" cy="242" r="22" fill="#ffb347" opacity=".22"/><path d="M70 250Q68 238 76 232Q74 240 80 242Q82 234 78 226Q92 236 86 250Z" fill="#ff8a3c"/><path d="M75 250Q74 243 78 240Q80 245 82 246Q84 242 83 238Q88 244 84 250Z" fill="#ffd25a"/>')
        tufts(18, 230, 296)
        if se == 'spring':
            for i in range(12): A(flower(rnd.uniform(10, 390), rnd.uniform(236, 296), rnd.choice(['#ffffff', '#ffe27a']), 1.6))
        if se == 'autumn':
            for i in range(16):
                x, y = rnd.uniform(8, 392), rnd.uniform(226, 296)
                A('<ellipse cx="%.1f" cy="%.1f" rx="3.4" ry="1.7" transform="rotate(%d %.1f %.1f)" fill="%s"/>' % (x, y, rnd.randint(0, 180), x, y, C('', rnd.choice(['#e8833a', '#d9552b', '#e6b33c']))))
    if tm == 'morning' and spot != 'forest':
        A('<linearGradient id="mist2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".28"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><rect y="176" width="400" height="50" fill="url(#mist2)"/>')
