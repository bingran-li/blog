"""The golden snake with the sun (Zarathustra: "a golden sun, with the serpent of knowledge around it").

Builds on the files make_assets.py writes to docs/public/brand/ and adds:
  sun-seal.svg / sun-seal-dark.svg   the homepage emblem: the sun centred on the whole snake,
                                     a little smaller than it. The sun itself is left blank
                                     (烘云托月: only its surroundings are washed in pale gold),
                                     brush rays leave its rim, and both loops of the snake reach
                                     out over the rim, so the snake is in the sun and coils round it.
  sun-seal-live.svg / -dark          the same, grouped for animation (docs/.vitepress/theme/components/SunSeal.vue)
  sun-glow.svg                       the earlier variant: a glowing disc inside the empty loop.

Run after make_assets.py:  python3 brand/make_sun.py   (standard library only)
"""
import math
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'docs' / 'public' / 'brand'


def inner(name):
    s = (OUT / name).read_text()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    body = re.sub(r'^.*?<svg[^>]*>', '', s, flags=re.S).rsplit('</svg>', 1)[0]
    return vb, body


def place(name):
    # every logo file shares the same frame: x 3..97, y 22.99..77
    vb, body = inner(name)
    return f'<svg x="3" y="22.99" width="94" height="54.01" viewBox="{vb}">{body}</svg>'


def knockout(colour):
    # the flat silhouette, padded, in the background colour: rays stop short of the snake's body
    vb, body = inner('logo.svg')
    d = re.search(r' d="([^"]+)"', body).group(1)
    return (f'<svg x="3" y="22.99" width="94" height="54.01" viewBox="{vb}"><path d="{d}" '
            f'fill="{colour}" stroke="{colour}" stroke-width="3" stroke-linejoin="round"/></svg>')


CX, CY = 50.0, 50.0           # centre of the whole figure
R_SUN = 30.0                  # the blank sun: a little smaller than the snake (half-width 47)


def wash(colour, opacity, r_in=R_SUN, r_out=40.0):
    a = r_in / r_out
    return (f'<defs><radialGradient id="wash" cx="{CX}" cy="{CY}" r="{r_out}" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{colour}" stop-opacity="0"/>'
            f'<stop offset="{a - 0.04:.3f}" stop-color="{colour}" stop-opacity="0"/>'
            f'<stop offset="{a:.3f}" stop-color="{colour}" stop-opacity="{opacity}"/>'
            f'<stop offset="{a + (1 - a) * 0.4:.3f}" stop-color="{colour}" stop-opacity="{opacity * 0.38:.2f}"/>'
            f'<stop offset="1" stop-color="{colour}" stop-opacity="0"/></radialGradient></defs>'
            f'<circle cx="{CX}" cy="{CY}" r="{r_out}" fill="url(#wash)"/>')


def rays(colour, n=24, r0=31.5, long=43.0, short=37.5, w=1.5, style=None, seed=0, live=False, reach=1.0, base=3.5, span=13.0, sides=True):
    # brush strokes: full width at the sun's rim, to a point outside.
    # style None: long and short alternate (regular). Otherwise lengths vary, like a hand-drawn sun:
    #   'free'   uneven lengths and widths, small jitter in angle
    #   'rising' the same, longer towards the top and shorter at the bottom
    import random
    rnd = random.Random(seed)
    out = []
    for k in range(n):
        t = math.pi / n + 2 * math.pi * k / n
        if style is None:
            r1, ww = (long, w) if k % 2 == 0 else (short, w * 0.8)
        else:
            t += rnd.uniform(-0.35, 0.35) * math.pi / n
            ln = rnd.uniform(0.25, 1.0) ** 0.8                      # 0..1, most rays mid-length
            if style == 'rising':
                up = -math.sin(t)                                    # +1 at the top, -1 at the bottom
                ln = min(1.0, max(0.12, ln * (0.72 + 0.42 * up)))
                if not sides and -0.8 < math.sin(t) < -0.4:
                    ln = max(ln, 0.8)   # the two upper diagonals both long, so left and right balance
            r1 = r0 + reach * (base + ln * span)                    # base + span: shortest and longest past the rim
            ww = w * (0.65 + 0.55 * ln)
        c, s = math.cos(t), math.sin(t)
        nx, ny = -s, c
        if not sides and abs(s) < 0.4:
            continue   # none level with the loops, where they would only poke out on one side; the diagonals stay
        if live:
            # for the animated seal: each ray drawn along +x from its base and placed by a transform,
            # so CSS can scale it from the rim outward. Two wrappers: the idle wave and the breath multiply.
            # --k: position round the sun, clockwise from the top (0..1); --d: distance from the top (0..1)
            deg = math.degrees(t)
            k = ((deg + 90) % 360) / 360
            dtop = abs(((deg + 90) + 180) % 360 - 180) / 180
            out.append(f'<g transform="translate({CX + r0 * c:.2f},{CY + r0 * s:.2f}) rotate({deg:.1f})">'
                       f'<g class="rb" style="--d:{dtop:.3f}"><path class="rw" style="--k:{k:.3f}" '
                       f'd="M0,{-ww / 2:.2f} L{r1 - r0:.2f},0 L0,{ww / 2:.2f}Z" fill="{colour}"/></g></g>')
            continue
        out.append(f'<path d="M{CX + r0 * c + nx * ww / 2:.2f},{CY + r0 * s + ny * ww / 2:.2f} '
                   f'L{CX + r1 * c:.2f},{CY + r1 * s:.2f} '
                   f'L{CX + r0 * c - nx * ww / 2:.2f},{CY + r0 * s - ny * ww / 2:.2f}Z" fill="{colour}"/>')
    # no rays inside the two loops (there they read as the ticks of a clock)
    mask = ('<mask id="loops" maskUnits="userSpaceOnUse" x="-10" y="-10" width="120" height="120">'
            '<rect x="-10" y="-10" width="120" height="120" fill="#fff"/>'
            '<ellipse cx="31.6" cy="50" rx="17.6" ry="19.6" fill="#000"/>'
            '<ellipse cx="68.5" cy="50.3" rx="17.4" ry="19.6" fill="#000"/></mask>')
    return f'<defs>{mask}</defs><g mask="url(#loops)">{"".join(out)}</g>'


def svg(vb, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{body}</svg>\n'


# chosen: uneven rays, longer towards the top (a sun rising, pushing upward), and long:
# 1.35 times the first draft, and more uneven: the short ones shorter, the long ones much longer
RAYS = dict(style='rising', seed=11, reach=1.35, base=1.8, span=19.0, sides=False)
# the frame: the snake (x 3..97), the halo (r 40) and the tips of the rays, with a small margin
_tips = [tuple(map(float, m)) for m in re.findall(r' L([\d.-]+),([\d.-]+) ', rays('#000', **RAYS))]
_top = min([CY - 40] + [y for x, y in _tips]) - 1.5
_bot = max([CY + 40] + [y for x, y in _tips]) + 1.5
SEAL_VB = f'0 {_top:.1f} 100 {_bot - _top:.1f}'
print('viewBox', SEAL_VB)
(OUT / 'sun-seal.svg').write_text(svg(SEAL_VB,
    wash('#E3CD94', 0.8) + rays('#A8832F', **RAYS) + knockout('#FCFBF8') + place('snake-brush.svg')))
(OUT / 'sun-seal-dark.svg').write_text(svg(SEAL_VB,
    wash('#8F7032', 0.55) + rays('#D9B35A', **RAYS) + knockout('#151514') + place('snake-brush-dark.svg')))

# the live seal (SunSeal.vue animates it): the same picture, with groups for the halo, the rays and the snake
for name, wash_args, ray_c, ko_c, snake in (('sun-seal-live.svg', ('#E3CD94', 0.8), '#A8832F', '#FCFBF8', 'snake-brush.svg'),
                                             ('sun-seal-live-dark.svg', ('#8F7032', 0.55), '#D9B35A', '#151514', 'snake-brush-dark.svg')):
    (OUT / name).write_text(svg(SEAL_VB,
        f'<g class="halo">{wash(*wash_args)}</g><g class="rays">{rays(ray_c, live=True, **RAYS)}</g>'
        f'<g class="coil">{knockout(ko_c)}{place(snake)}</g>'))

glow = ('<defs><radialGradient id="g"><stop offset="0" stop-color="#F2D58A"/>'
        '<stop offset="0.7" stop-color="#C9A04A"/><stop offset="1" stop-color="#A8832F"/></radialGradient></defs>'
        + place('snake-ink.svg') + '<circle cx="70.1" cy="50" r="8.6" fill="url(#g)"/>')
(OUT / 'sun-glow.svg').write_text(svg('3 22.99 94 54.01', glow))

for f in ('sun-seal.svg', 'sun-seal-dark.svg', 'sun-seal-live.svg', 'sun-seal-live-dark.svg', 'sun-glow.svg'):
    print(f, (OUT / f).stat().st_size, 'bytes')
