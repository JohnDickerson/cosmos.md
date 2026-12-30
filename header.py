#!/usr/bin/env python3
"""Draw header.svg: COSMOS.md in black and white, with a merry fellow in the badge.

The first O is the Farey tessellation of the hyperbolic disk, the second is a
sunflower (golden-angle spiral), each S is an integral sign, the beard curls are
logarithmic spirals and the river is a partial Fourier series.
"""
from math import atan2, cos, exp, hypot, pi, sin, sqrt, tan
from pathlib import Path

W, H = 1520, 430
out = []


def fmt(pts):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def smooth(pts, n=16, relax=0):
    """Catmull-Rom through pts, any dimension."""
    p = [pts[0]] + list(pts) + [pts[-1]]
    res = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            res.append(tuple(
                0.5 * (2*q + (r-o)*t + (2*o-5*q+4*r-s)*t*t + (3*q-o-3*r+s)*t**3)
                for o, q, r, s in zip(a, b, c, d)))
    res.append(tuple(pts[-1]))
    for _ in range(relax):  # iron out the knots, ends pinned
        res = [res[0]] + [tuple((a+2*b+c)/4 for a, b, c in zip(u, v, w))
                          for u, v, w in zip(res, res[1:], res[2:])] + [res[-1]]
    return res


def brush(pts, fill="#000", ox=0, oy=0, k=1, raw=False, relax=0):
    """A stroke through (x, y, width) points whose width swells and thins."""
    s = [(ox + k*x, oy + k*y, k*w) for x, y, w in (pts if raw else smooth(pts, relax=relax))]
    left, right = [], []
    for i, (x, y, w) in enumerate(s):
        x0, y0, _ = s[max(i-1, 0)]
        x1, y1, _ = s[min(i+1, len(s)-1)]
        d = hypot(x1-x0, y1-y0) or 1
        nx, ny = -(y1-y0)/d*w/2, (x1-x0)/d*w/2
        left.append((x+nx, y+ny))
        right.append((x-nx, y-ny))
    out.append(f'<polygon points="{fmt(left + right[::-1])}" fill="{fill}"/>')
    for x, y, w in (s[0], s[-1]):
        dot(x, y, w/2, fill)


def dot(x, y, r, fill="#000"):
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{fill}"/>')


def blob(pts, fill="#000", ox=0, oy=0, k=1):
    """Closed smooth shape."""
    p = [pts[-1]] + list(pts) + [pts[0], pts[1]]
    res = smooth(p)[16:-16]
    out.append(f'<polygon points="{fmt([(ox+k*x, oy+k*y) for x, y in res])}" fill="{fill}"/>')


def curl(x, y, r, start, turns, w, fill="#000", hand=1):
    """Logarithmic spiral winding in to (x, y) from radius r."""
    n = 70
    pts = []
    for i in range(n+1):
        t = i/n
        rr, a = r*exp(-2.3*t), start + hand*2*pi*turns*t
        pts.append((x+rr*cos(a), y+rr*sin(a), w*(1-0.6*t)))
    brush(pts, fill, raw=True)


def farey(cx, cy, R, depth):
    """Geodesics joining Farey neighbours, in the Poincare disk."""
    def angle(p, q):
        return 2*atan2(p, q)

    def geodesic(a, b, w):
        d = (b-a) % (2*pi)
        x0, y0, x1, y1 = cx+R*cos(a), cy-R*sin(a), cx+R*cos(b), cy-R*sin(b)
        if abs(d-pi) < 1e-9:
            path = f"M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}"
        else:
            r = R*abs(tan(d/2))
            path = f"M{x0:.1f} {y0:.1f}A{r:.1f} {r:.1f} 0 0 {1 if d < pi else 0} {x1:.1f} {y1:.1f}"
        out.append(f'<path d="{path}" fill="none" stroke="#000" stroke-width="{w:.1f}"/>')

    def split(l, r, n, sign):
        if n == 0:
            return
        m = (l[0]+r[0], l[1]+r[1])
        for u, v in ((l, m), (m, r)):
            geodesic(sign*angle(*u), sign*angle(*v), 0.8 + 0.7*n)
            split(u, v, n-1, sign)

    geodesic(0, pi, 5)
    for sign in (1, -1):
        split((0, 1), (1, 0), depth, sign)


def ring(cx, cy, R, w):
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff" stroke="#000" stroke-width="{w}"/>')


# ---------------------------------------------------------------- the badge
bx, by, bs = 40, 95, 230
out.append(f'<rect x="{bx}" y="{by}" width="{bs}" height="{bs}" rx="36" fill="#000"/>')


def B(pts):
    return [(bx+p[0], by+p[1], *p[2:]) for p in pts]


# beard: a mass, then curls
blob(B([(70, 118), (115, 128), (160, 118), (178, 150), (160, 186), (115, 212), (70, 186), (52, 150)]), "#fff")
for x, y, r, a, h in ((60, 176, 21, -1.2, -1), (170, 176, 21, pi+1.2, 1),
                      (88, 199, 19, -1.4, -1), (142, 199, 19, pi+1.4, 1)):
    dot(bx+x, by+y, r, "#fff")
    curl(bx+x, by+y, r*0.72, a, 1.5, 5, "#000", h)
# face
blob(B([(74, 100), (115, 94), (156, 100), (160, 126), (142, 146), (115, 150), (88, 146), (70, 126)]), "#fff")
brush(B([(82, 116, 3), (91, 108, 6), (101, 115, 3)]))
brush(B([(129, 115, 3), (139, 108, 6), (148, 116, 3)]))
brush(B([(108, 124, 3), (115, 133, 5), (122, 124, 3)]))
brush(B([(70, 139, 3), (92, 147, 11), (115, 139, 5), (138, 147, 11), (160, 139, 3)]))
brush(B([(101, 158, 3), (115, 165, 7), (129, 158, 3)]))
# hat: tall, battered, wide in the brim
blob(B([(76, 90), (82, 52), (96, 27), (112, 35), (130, 24), (148, 50), (155, 90), (115, 98)]), "#fff")
brush(B([(28, 82, 5), (62, 94, 15), (115, 99, 17), (168, 94, 15), (202, 78, 5)]), "#fff")
brush(B([(78, 77, 9), (115, 84, 9), (153, 77, 9)]))
# feather
brush(B([(146, 80, 4), (166, 58, 15), (181, 36, 19), (186, 14, 3)]), "#fff")
brush(B([(148, 78, 2.4), (166, 58, 2.4), (180, 36, 2), (185, 20, 1)]))
for x, y in ((163, 62), (171, 50), (178, 38)):
    brush(B([(x, y, 1.8), (x+11, y-3, 1.8)]))
    brush(B([(x, y, 1.8), (x-5, y-10, 1.8)]))

# ---------------------------------------------------------------- the letters
top = 128

# C, a crescent with a curl
brush([(128, 34, 30), (112, 10, 17), (78, 0, 12), (36, 22, 30), (14, 80, 44),
       (34, 138, 30), (78, 160, 14), (116, 144, 9), (134, 118, 4)], ox=306, oy=top, relax=60)

# O, hyperbolic
farey_c = (548, top+80)
ring(*farey_c, 77, 18)
farey(*farey_c, 69, 5)

# S, an integral
S = [(108, 26, 30), (92, 4, 15), (60, -4, 11), (28, 16, 24), (30, 50, 36),
     (66, 82, 40), (98, 114, 36), (94, 148, 24), (60, 166, 11), (26, 158, 15), (10, 134, 30)]
brush(S, ox=658, oy=top, relax=60)

# M, in boots, mid-dance
mx = 832
brush([(6, 22, 24), (14, 2, 13), (38, 0, 16), (50, 30, 28), (44, 80, 32), (34, 128, 30)], ox=mx, oy=top, relax=30)
brush([(40, 6, 14), (66, 48, 24), (90, 92, 22), (98, 104, 8)], ox=mx, oy=top, relax=30)
brush([(98, 104, 8), (108, 88, 16), (128, 44, 18), (152, 4, 12)], ox=mx, oy=top, relax=30)
brush([(190, 22, 24), (182, 2, 13), (158, 0, 16), (146, 30, 28), (152, 80, 32), (164, 122, 30)], ox=mx, oy=top, relax=30)


def boot(x, y, hand, tilt):
    shape = [(-19, -14), (19, -14), (19, 14), (44, 22), (62, 14), (64, 30), (48, 42), (10, 42), (-20, 42), (-22, 16)]
    c, s = cos(tilt), sin(tilt)
    place = lambda p: (x + hand*(p[0]*c - p[1]*s), y + p[0]*s + p[1]*c)
    blob([place(p) for p in shape])
    cuff = [place(p) for p in ((-23, -15), (0, -11), (23, -15))]
    brush([(*p, 11) for p in cuff])
    line = [place(p) for p in ((-22, -4), (0, 0), (22, -4))]
    brush([(*p, 3.5) for p in line], "#fff")


boot(mx+32, top+128, -1, 0.0)
boot(mx+168, top+122, 1, -0.32)

# O, a sunflower
sun = (1163, top+80)
ring(*sun, 77, 18)
golden = pi*(3-sqrt(5))
for n in range(1, 142):
    r = 5.3*sqrt(n)
    dot(sun[0]+r*cos(n*golden), sun[1]+r*sin(n*golden), 1.0+0.014*n)

brush(S, ox=1267, oy=top, relax=60)

# .md, small
dx, dy = 1396, top+118
dot(dx, dy+40, 5.5)
brush([(14, 12, 6), (18, 26, 8), (17, 42, 8)], ox=dx, oy=dy)
brush([(18, 22, 4), (27, 12, 6), (34, 24, 8), (33, 42, 8)], ox=dx, oy=dy)
brush([(34, 22, 4), (43, 12, 6), (50, 24, 8), (51, 38, 8), (56, 42, 4)], ox=dx, oy=dy)
brush([(82, 20, 4), (70, 12, 6), (62, 27, 9), (70, 42, 6), (83, 33, 4)], ox=dx, oy=dy)
brush([(76, -12, 4), (83, -8, 8), (83, 20, 8), (84, 38, 8), (89, 42, 4)], ox=dx, oy=dy)

# ---------------------------------------------------------------- the river
def river(x, phase, amp):
    t = 2*pi*x/210 + phase
    return amp*sum(sin(k*t)/k**1.6 for k in (1, 2, 3))


for y, phase, x0, x1, w in ((352, 0, 330, 1400, 5), (368, 0.7, 430, 1300, 3)):
    pts = []
    for i in range(301):
        t = i/300
        x = x0 + (x1-x0)*t
        pts.append((x, y+river(x, phase, 6), 0.6 + w*sin(pi*t)**0.5))
    brush(pts, raw=True)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="COSMOS.md">\n'
       f'<rect width="{W}" height="{H}" fill="#fff"/>\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).resolve().with_name("header.svg").write_text(svg, encoding="utf-8")
