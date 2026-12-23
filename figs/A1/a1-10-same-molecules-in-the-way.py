"""A1, Chapter 10, fig:bee-same-molecules. A beam through a short and a tall layer meets the same number of molecules."""

import random

from _a1_10 import EDGE, STRUT, TEA, W, glass, page, seen, tint

from chb.figlib import FULL, figure

COLOURS = "real"
MM, FLOOR, WIDE, BEAM, IN, R = 0.085, 1.35, 3.2, 1.0, 24, 0.085
DEPTHS = ((30, 1.0), (48, 0.625))


def places(high, n, inside, seed, taken=()):
    """n dots in the beam or beside it, none on another."""
    r, out = random.Random(seed), []
    while len(out) < n:
        x, y = r.uniform(-WIDE / 2 + 0.15, WIDE / 2 - 0.15), r.uniform(0.13, high - 0.13)
        if (abs(x) < BEAM / 2 - R) if inside else (abs(x) > BEAM / 2 + R):
            if all((x - a) ** 2 + (y - b) ** 2 > 0.23 ** 2 for a, b in (*out, *taken)):
                out.append((x, y))
    return out


@figure("a1-10-same-molecules-in-the-way", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Two glasses with a beam of light from above. In the left one the liquid stands 30 mm high and 24 molecules lie in the beam, close together. In the right one it "
            "stands 48 mm high, and again 24 molecules lie in the beam, farther apart.")
def same(c):
    page(c, FULL, 2.9)
    for x, (mm, share), seed in ((3.4, DEPTHS[0], 3), (9.6, DEPTHS[1], 5)):
        high = mm * MM
        glass(c, x, FLOOR, WIDE, 4.6, high, tint(seen(TEA, 56, share), 0.62))
        c.polygon([(x - BEAM / 2, FLOOR), (x + BEAM / 2, FLOOR), (x + BEAM / 2, 6.4), (x - BEAM / 2, 6.4)], fill="#FBE48A", color=None, opacity=0.6)
        c.arrow((x, 7.05), (x, 6.35), color="#C08A00", width=1.8)
        dots = places(high, IN, True, seed)
        assert len(dots) == 24
        for a, b in dots:
            c.circle((x + a, FLOOR + b), R, fill="#6B3E0C", color=None)
        for a, b in places(high, round(IN * (WIDE - BEAM) / BEAM * 0.8), False, seed + 10, dots):
            c.circle((x + a, FLOOR + b), R, fill="#C9A97C", color=None)
        x1 = x + WIDE / 2 + 0.3
        c.arrow((x1, FLOOR), (x1, FLOOR + high), color=EDGE, width=0.9, both=True)
        c.text((x1 + 0.1, FLOOR + high / 2), STRUT + f"{mm} mm", pos="right")
        c.text((x, 0.6), STRUT + "24 in the beam")
