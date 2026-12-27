# おさんぽで見つかる場所の背景（make_bg.py から よばれる）
# spot_scene(spot, A, C, P, tm, se, skyb): 空・太陽/月は make_bg.py が描いたあとに、景色をかさねる
import random, math

SPOTS = ['river', 'flower', 'forest', 'camp', 'koya', 'umibe', 'onsen']

def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def mix(a, b, t):
    A, B = hx(a), hx(b); return '#%02x%02x%02x' % tuple(round(A[i] + (B[i] - A[i]) * t) for i in range(3))

def spot_scene(spot, A, C, P, tm, se, skyb):
    rnd = random.Random({'river': 11, 'flower': 23, 'forest': 37, 'camp': 51, 'koya': 67, 'umibe': 79, 'onsen': 97}[spot])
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

    elif spot == 'koya':
        # 山小屋の中（かべ・ゆか・まど・たな・ストーブ）
        W = lambda c: C('', c)
        A('<rect width="400" height="224" fill="%s"/>' % W('#d6a46c'))
        for i, y in enumerate(range(14, 224, 21)):
            A('<rect y="%d" width="400" height="21" fill="%s"/>' % (y, W(['#d6a46c', '#cf9c63', '#dbab74'][i % 3])))
            A('<path d="M0 %dH400" stroke="%s" stroke-width="1.6"/>' % (y, W('#a8743f')))
            for k in range(3):
                kx = rnd.uniform(10, 390)
                A('<ellipse cx="%.1f" cy="%.1f" rx="3" ry="1.6" fill="none" stroke="%s" stroke-width="1"/>' % (kx, y + rnd.uniform(6, 15), W('#b07a45')))
            for k in range(2):
                A('<path d="M%.1f %dv21" stroke="%s" stroke-width="1.2" opacity=".6"/>' % (rnd.uniform(0, 400), y, W('#a8743f')))
        # 天井のはり
        A('<rect width="400" height="16" fill="%s"/><path d="M0 16H400" stroke="%s" stroke-width="2"/>' % (W('#8a5a33'), W('#5f3d20')))
        # まど（外の景色）
        sky = {'morning': ('#a8d6ff', '#ffe8d2'), 'day': ('#7fc0ff', '#dcf1ff'), 'evening': ('#6f68a9', '#ffb27a'), 'night': ('#10163d', '#34417c')}[tm]
        A('<defs><linearGradient id="ws" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient><clipPath id="wc"><rect x="40" y="44" width="104" height="84"/></clipPath></defs>' % sky)
        A('<g clip-path="url(#wc)"><rect x="40" y="44" width="104" height="84" fill="url(#ws)"/>')
        if tm == 'night':
            A('<g fill="#fff">' + ''.join('<circle cx="%.1f" cy="%.1f" r="%.1f" opacity="%.2f"/>' % (rnd.uniform(42, 142), rnd.uniform(46, 100), rnd.choice([.7, 1, 1.2]), rnd.uniform(.5, 1)) for i in range(12)) + '</g><circle cx="116" cy="64" r="9" fill="#fff2b8"/>')
        elif tm == 'evening': A('<circle cx="120" cy="104" r="13" fill="#ff8f45"/>')
        elif tm == 'morning': A('<circle cx="118" cy="92" r="8" fill="#fff3c4"/>')
        else: A('<circle cx="118" cy="62" r="8" fill="#ffd84f"/>')
        A('<path d="M40 112Q80 96 120 104T150 100V130H40Z" fill="%s"/>' % C('far'))
        A('<path d="M40 120Q90 110 150 118V130H40Z" fill="%s"/>' % C('g1'))
        A(pine(66, 118, 40)); A(pine(84, 116, 30))
        A('</g>')
        A('<rect x="40" y="44" width="104" height="84" fill="#fff" opacity="%s"/>' % ('.06' if tm == 'night' else '.12'))
        A('<g fill="none" stroke="%s" stroke-linecap="round"><rect x="40" y="44" width="104" height="84" stroke-width="7"/><path d="M92 44V128M40 86H144" stroke-width="4"/></g>' % W('#7d4f2a'))
        A('<rect x="32" y="128" width="120" height="8" rx="2" fill="%s" stroke="%s" stroke-width="1.5"/>' % (W('#9a6a3e'), W('#5f3d20')))
        cur = W({'spring': '#f3a9b8', 'summer': '#8cc7d8', 'autumn': '#e7a35a', 'winter': '#d9675f'}[se])
        A('<path d="M28 30H58Q50 70 58 132H28Z" fill="%s" stroke="%s" stroke-width="1.5"/><path d="M156 30H126Q134 70 126 132H156Z" fill="%s" stroke="%s" stroke-width="1.5"/>' % (cur, W('#8a4a3a'), cur, W('#8a4a3a')))
        A('<path d="M22 30H162" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % W('#5f3d20'))
        # かべの時計
        A('<circle cx="190" cy="44" r="14" fill="%s" stroke="%s" stroke-width="3"/><path d="M190 44V35M190 44H197" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % (W('#fff8ec'), W('#7d4f2a'), W('#4a2814')))
        # たな
        sx = 222
        A('<rect x="%d" y="94" width="92" height="7" rx="2" fill="%s" stroke="%s" stroke-width="1.6"/><path d="M%d 101l6 10M%d 101l-6 10" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (sx, W('#9a6a3e'), W('#5f3d20'), sx + 10, sx + 82, W('#7d4f2a')))
        for x, h, c in [(6, 22, '#c45a4a'), (14, 26, '#5a7fa8'), (22, 20, '#e2b84c'), (29, 24, '#6f9a5a')]:
            A('<rect x="%d" y="%d" width="7" height="%d" rx="1" fill="%s" stroke="%s" stroke-width="1.2"/>' % (sx + x, 94 - h, h, W(c), W('#4a2814')))
        A('<path d="M%d 94v-14q0-4 4-4h8q4 0 4 4v14z" fill="%s" stroke="%s" stroke-width="1.2"/><rect x="%d" y="74" width="18" height="4" rx="1.5" fill="%s"/>' % (sx + 44, W('#eef5f8'), W('#4a2814'), sx + 43, W('#c98a4a')))
        A('<path d="M%d 94l2-12h12l2 12z" fill="%s" stroke="%s" stroke-width="1.2"/>' % (sx + 68, W('#c46a3c'), W('#4a2814')))
        A('<g fill="%s" stroke="%s" stroke-width="1.4"><circle cx="%d" cy="78" r="6"/><circle cx="%d" cy="80" r="5"/><circle cx="%d" cy="80" r="5"/></g>' % (W('#7fb86a'), W('#46703a'), sx + 76, sx + 70, sx + 82))
        # まきストーブ
        A('<rect x="339" y="16" width="12" height="118" fill="%s" stroke="%s" stroke-width="1.6"/>' % (W('#4b4b52'), W('#2a2a30')))
        A('<rect x="318" y="134" width="54" height="72" rx="6" fill="%s" stroke="%s" stroke-width="2"/><rect x="326" y="150" width="38" height="30" rx="4" fill="%s" stroke="%s" stroke-width="1.6"/>' % (W('#55555c'), W('#2a2a30'), W('#2f2f36'), W('#1d1d22')))
        if se == 'winter' or tm in ('evening', 'night'):
            A('<g transform="translate(-28 0)"><circle cx="373" cy="166" r="30" fill="#ffb347" opacity=".25"/><path d="M362 178Q360 166 368 158Q366 166 372 168Q374 160 370 152Q384 162 380 178Z" fill="#ff8a3c"/><path d="M367 178Q366 171 370 168Q372 173 374 174Q376 170 375 166Q380 172 376 178Z" fill="#ffd25a"/></g>')
        A('<path d="M322 206v10M368 206v10" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % W('#2a2a30'))
        A('<g fill="%s" stroke="%s" stroke-width="1.4"><rect x="378" y="196" width="20" height="7" rx="3"/><rect x="380" y="189" width="18" height="7" rx="3"/><rect x="377" y="182" width="20" height="7" rx="3"/></g>' % (W('#a8743f'), W('#5f3d20')))
        # はばき・ゆか
        A('<rect y="218" width="400" height="8" fill="%s"/>' % W('#7d4f2a'))
        A('<rect y="226" width="400" height="74" fill="%s"/>' % W('#b98250'))
        A('<g stroke="%s" stroke-width="1.6">' % W('#94612f') + ''.join('<path d="M%.1f 226L%.1f 300"/>' % (200 + (x - 200) * .55, x) for x in range(-280, 700, 44)) + '</g>')
        A('<path d="M0 250H400M0 278H400" stroke="%s" stroke-width="1.2" opacity=".6"/>' % W('#94612f'))
        # ラグ
        rug = W({'spring': '#e58f8f', 'summer': '#7fb7c9', 'autumn': '#d98a4a', 'winter': '#c95f5f'}[se])
        A('<ellipse cx="192" cy="268" rx="150" ry="26" fill="%s" stroke="%s" stroke-width="2"/><ellipse cx="192" cy="268" rx="128" ry="19" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="7 5" opacity=".8"/>' % (rug, W('#7d3f2a'), W('#fff3dc')))
        if tm == 'night': A('<radialGradient id="kg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd98a" stop-opacity=".22"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient><rect width="400" height="300" fill="url(#kg)"/>')

    elif spot == 'umibe':
        # 海べ（水平線・波・すなはま・松）
        sea = {'spring': '#7fc4e4', 'summer': '#4fb3e0', 'autumn': '#6fa9cc', 'winter': '#86a9c2'}[se]
        sea2 = {'spring': '#5aa8d2', 'summer': '#2f94cc', 'autumn': '#538fb6', 'winter': '#6a8ea8'}[se]
        sand = {'spring': '#f1dfb4', 'summer': '#f4dca6', 'autumn': '#e9d3a2', 'winter': '#e8e4d8'}[se]
        sand2 = {'spring': '#e4cd98', 'summer': '#e8c98a', 'autumn': '#dcc08a', 'winter': '#d6d2c6'}[se]
        # とおくの島
        A('<path d="M250 172Q268 150 292 158Q310 150 330 172Z" fill="%s"/>' % mix(C('far'), skyb, .45))
        A('<path d="M20 172Q34 162 52 166Q62 160 76 172Z" fill="%s"/>' % mix(C('far'), skyb, .55))
        A('<rect y="171" width="400" height="60" fill="%s"/>' % C('', sea))
        A('<rect y="171" width="400" height="2" fill="#fff" opacity=".35"/>')
        A('<path d="M0 200Q100 194 200 200T400 198V231H0Z" fill="%s" opacity=".6"/>' % C('', sea2))
        if tm == 'night': A('<g fill="#fff2b8" opacity=".55">' + ''.join('<rect x="%.1f" y="%.1f" width="%.1f" height="1.6" rx=".8"/>' % (252 - w / 2 + rnd.uniform(-3, 3), y, w) for y, w in [(176, 22), (182, 18), (189, 14), (197, 12), (206, 9), (216, 7)]) + '</g>')
        elif tm == 'evening': A('<g fill="#ffb070" opacity=".65">' + ''.join('<rect x="%.1f" y="%.1f" width="%.1f" height="1.8" rx=".9"/>' % (300 - w / 2, y, w) for y, w in [(176, 40), (183, 30), (191, 24), (200, 18), (210, 12)]) + '</g>')
        else: A('<g stroke="#fff" stroke-width="1.6" stroke-linecap="round" fill="none" opacity=".7">' + ''.join('<path d="M%.1f %.1fq5-2.5 10 0"/>' % (rnd.uniform(0, 390), rnd.uniform(178, 226)) for i in range(14)) + '</g>')
        # ふね
        A('<g transform="translate(118 168)"><path d="M0 0h22l-4 5h-14z" fill="%s"/><path d="M10 0v-14l8 12z" fill="%s"/></g>' % (C('', '#8a5a33'), C('', '#fffaf0')))
        # すなはまと 波うちぎわ
        A('<path d="M0 232Q90 224 190 230T400 226V300H0Z" fill="%s"/>' % C('', sand))
        A('<path d="M0 232Q90 224 190 230T400 226" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".85"/><path d="M0 238Q100 231 200 236T400 233" fill="none" stroke="%s" stroke-width="2" opacity=".5"/>' % C('', sea))
        A('<path d="M0 270Q120 262 230 270T400 266V300H0Z" fill="%s"/>' % C('', sand2))
        if sn: A('<g fill="%s">%s</g>' % (SNOW, ''.join('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (rnd.uniform(0, 400), rnd.uniform(256, 296), rnd.uniform(12, 30), rnd.uniform(2, 4)) for i in range(10))))
        # 松（はまべの 松）
        def mpine(x, by, h, lean):
            o = '<path d="M%.1f %.1fQ%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round"/>' % (x, by, x + lean * .4, by - h * .5, x + lean, by - h, C('bark'), h * .07)
            for dx, dy, r in [(0, 0, 1), (-.9, .25, .7), (.9, .3, .75), (.2, -.35, .6)]:
                cx, cy, rr = x + lean + dx * h * .28, by - h + dy * h * .28, r * h * .2
                o += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="2.4"/>' % (cx, cy, rr * 1.6, rr * .7, C('', '#4f8a4a') if not sn else C('', '#5d8a6a'), C('bo'))
                if sn: o += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (cx, cy - rr * .35, rr * 1.2, rr * .3, SNOW)
            return o
        A(mpine(30, 236, 96, 18)); A(mpine(372, 232, 104, -22))
        # 貝がら・石
        for x, y in [(70, 262), (120, 284), (300, 276), (340, 258), (250, 292)]:
            A('<path d="M%d %dq5-9 10 0z" fill="%s" stroke="%s" stroke-width="1.2"/><path d="M%d %dl2-6M%d %dl0-7M%d %dl-2-6" stroke="%s" stroke-width=".9"/>' % (x - 5, y, C('', rnd.choice(['#f7c6c2', '#fff3e0', '#f2d6a6'])), C('', '#a8746a'), x - 2, y, x, y, x + 2, y, C('', '#a8746a')))
        for x, y, sc in [(160, 296, .7), (216, 262, .5)]: A(stone(x, y, sc))
        if se == 'summer' and tm != 'night':
            A('<g transform="translate(330 240)"><path d="M0 0L8 -46" stroke="%s" stroke-width="2.4"/><path d="M8 -46Q-14 -50 -26 -30Q8 -40 38 -34Q30 -50 8 -46Z" fill="%s" stroke="%s" stroke-width="1.5"/><path d="M8 -46Q4 -42 -6 -34M8 -46Q14 -42 20 -36" stroke="#fff" stroke-width="3"/></g>' % (C('', '#7d5229'), C('', '#e85a5a'), C('', '#8a2f2f')))

    elif spot == 'onsen':
        # 山の 露天ぶろ（竹がき・岩ぶろ・湯けむり・石どうろう）
        far_hills(158, .3)
        # 竹がき
        fc = C('', {'spring': '#c9b27a', 'summer': '#bfa86e', 'autumn': '#b89a62', 'winter': '#c4b48c'}[se])
        A('<rect x="0" y="150" width="400" height="56" fill="%s"/>' % fc)
        A('<g stroke="%s" stroke-width="1.4" opacity=".55">%s</g>' % (C('', '#8a6a3a'), ''.join('<path d="M%d 150v56"/>' % x for x in range(6, 400, 9))))
        A('<g stroke="%s" stroke-width="5" stroke-linecap="round"><path d="M0 162H400M0 194H400"/></g><g stroke="%s" stroke-width="2"><path d="M0 162H400M0 194H400"/></g>' % (C('', '#6b4a28'), C('', '#a07a48')))
        A('<path d="M0 150H400" stroke="%s" stroke-width="3"/>' % C('bk'))
        if sn: A('<rect x="0" y="146" width="400" height="5" rx="2" fill="%s"/>' % SNOW)
        # かきの 向こうの 木（春は さくら・秋は もみじ）
        big = se in ('spring', 'autumn')
        A(trunk(336, 120, 160, 12)); A(crown(336, 104, 36, C('big') if big else None, C('bigo') if big else None, C('bighi') if big else None))
        A(crown(52, 128, 22, C('big') if big else None, C('bigo') if big else None, C('bighi') if big else None))
        # 地面（石だたみ）
        A('<path d="M0 204H400V300H0Z" fill="%s"/>' % C('', {'spring': '#cfc6b4', 'summer': '#c9c0ac', 'autumn': '#cbbfa6', 'winter': '#dcd8d0'}[se]))
        stn = ''.join('<path d="M%.1f %.1fl%.1f -2l%.1f 3l-2 %.1fl-%.1f 2z"/>' % (x, y, rnd.uniform(18, 26), rnd.uniform(4, 8), rnd.uniform(9, 13), rnd.uniform(18, 26)) for x, y in [(rnd.uniform(-10, 390), rnd.uniform(244, 290)) for i in range(26)])
        A('<g fill="%s" stroke="%s" stroke-width="1.4" opacity=".7">%s</g>' % (C('', '#b8ad98'), C('', '#8e8470'), stn))
        # 岩ぶろ
        yu = C('', {'spring': '#a8ddd4', 'summer': '#9fd6cf', 'autumn': '#a2d2c8', 'winter': '#b2dcd6'}[se])
        A('<ellipse cx="150" cy="222" rx="132" ry="22" fill="%s"/>' % yu)
        A('<ellipse cx="150" cy="226" rx="118" ry="14" fill="#fff" opacity=".22"/>')
        if tm == 'night': A('<ellipse cx="200" cy="224" rx="34" ry="5" fill="#fff2b8" opacity=".35"/>')
        elif tm == 'evening': A('<ellipse cx="220" cy="224" rx="40" ry="5" fill="#ffc08a" opacity=".35"/>')
        rocks = []
        for i in range(22):
            a = i / 22 * 6.283
            x, y = 150 + math.cos(a) * 134, 222 + math.sin(a) * 24
            rocks.append((x, y + (4 if math.sin(a) > 0 else 0), rnd.uniform(.9, 1.5) * (1.2 if math.sin(a) > 0 else .85)))
        for x, y, sc in sorted(rocks, key=lambda r: r[1]): A(stone(x, y, sc))
        # 湯けむり
        A('<g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="%s">%s</g>' % ('.35' if tm == 'night' else '.6', ''.join('<path d="M%d %dq-8-10 0-20q8-10 0-20"/>' % (x, y) for x, y in [(70, 214), (120, 206), (170, 212), (222, 208)])))
        # おけ
        A('<g transform="translate(296 250)"><path d="M-12 -12h24l-3 14h-18z" fill="%s" stroke="%s" stroke-width="2" stroke-linejoin="round"/><path d="M-11 -7h22M-10 -2h20" stroke="%s" stroke-width="1.6"/></g>' % (C('', '#e0b878'), C('bk'), C('', '#9a6a34')))
        # 石どうろう
        lc = C('rock')
        A('<g transform="translate(372 214)" stroke="%s" stroke-width="2" stroke-linejoin="round"><rect x="-4" y="0" width="8" height="34" fill="%s"/><rect x="-12" y="30" width="24" height="7" rx="2" fill="%s"/><rect x="-10" y="-14" width="20" height="14" fill="%s"/><path d="M-18 -14L0 -30L18 -14Z" fill="%s"/><circle cx="0" cy="-34" r="3.5" fill="%s"/></g>' % (C('ro'), lc, lc, lc, lc, lc))
        A('<rect x="365" y="204" width="14" height="8" fill="%s"/>' % ('#ffd77a' if tm in ('evening', 'night') else C('', '#5a5048')))
        if tm in ('evening', 'night'): A('<circle cx="372" cy="208" r="26" fill="#ffd77a" opacity=".22"/>')
        if sn:
            A('<g fill="%s">%s</g>' % (SNOW, ''.join('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (rnd.uniform(0, 400), rnd.uniform(250, 296), rnd.uniform(10, 26), rnd.uniform(2, 3.5)) for i in range(9))))
            A('<path d="M354 184L372 168L390 184Z" fill="%s"/>' % SNOW)
        if se == 'autumn':
            for i in range(10): A('<path d="M%.1f %.1fl3 -4l3 4l-3 4z" fill="%s"/>' % (rnd.uniform(10, 390), rnd.uniform(246, 296), C('', rnd.choice(['#e0602c', '#f0a030', '#c8402a']))))
        if se == 'spring':
            for i in range(12): A('<ellipse cx="%.1f" cy="%.1f" rx="2.4" ry="1.6" fill="%s"/>' % (rnd.uniform(10, 390), rnd.uniform(214, 296), C('', '#f7c3d2')))
    if tm == 'morning' and spot not in ('forest', 'koya'):
        A('<linearGradient id="mist2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".28"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><rect y="176" width="400" height="50" fill="url(#mist2)"/>')
