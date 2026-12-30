#!/usr/bin/env python3
"""Draw header.svg: a night sky where every star is a prime on Ulam's spiral."""
from pathlib import Path

W, H, STEP = 1200, 360, 8


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))


def ulam(x, y):
    """Number at (x, y) on the square spiral: 1 at the origin, 2 to its right, counterclockwise."""
    k = max(abs(x), abs(y))
    m = (2 * k + 1) ** 2
    if y == -k:
        return m - (k - x)
    if x == -k:
        return m - 2 * k - (y + k)
    if y == k:
        return m - 4 * k - (x + k)
    return m - 6 * k - (k - y)


stars = []
for x in range(-W // (2 * STEP), W // (2 * STEP) + 1):
    for y in range(-H // (2 * STEP), H // (2 * STEP) + 1):
        n = ulam(x, y)
        if is_prime(n):
            twin = is_prime(n - 2) or is_prime(n + 2)
            r, fill = (2.1, "#ffd98a") if twin else (1.3, "#8fa3d9")
            stars.append(f'<circle cx="{W/2 + x*STEP:g}" cy="{H/2 - y*STEP:g}" r="{r}" fill="{fill}"/>')

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="COSMOS, over a sky of primes on Ulam's spiral, twin primes in gold">
<rect width="{W}" height="{H}" fill="#0a0d1f"/>
{chr(10).join(stars)}
<rect x="270" y="115" width="660" height="130" rx="14" fill="#0a0d1f"/>
<text x="609" y="211" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif" font-size="92" letter-spacing="18" fill="#fff">COSMOS</text>
</svg>
"""
Path(__file__).resolve().with_name("header.svg").write_text(svg, encoding="utf-8")
