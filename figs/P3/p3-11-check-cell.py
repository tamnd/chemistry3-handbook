"""P3, Chapter 11, fig:osm-check-cell. One cell in three liquids."""

from _p3_11 import BRINE, POOL, SALT_WATER, STEAM, beaker, ion, page, places, words

from chb.figlib import FULL, figure

CELL, SKIN = "#F6CFCB", "#8E2A2A"


@figure("p3-11-check-cell", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Three beakers, each with the same oval cell in the middle that holds 0.30 mole in a litre of particles that cannot pass. Liquid 1 has 0.15 mole in a litre of table salt, as 7 positive and 7 negative ions. Liquid 2 has 0.30, as 14 and 14. Liquid 3 has 0.30 of urea, as 14 grey particles.")
def cell(c):
    page(c, FULL, 2.6)
    for k, (name, sub, n) in enumerate((("table salt", "0.15 mol/L", 14), ("table salt", "0.30 mol/L", 28), ("urea", "0.30 mol/L", 14))):
        x, y0 = 2.35 + 4.4 * k, 1.45
        top_ = beaker(c, x, y0, 3.9, 3.95, 0.88, POOL if k == 2 else SALT_WATER, STEAM if k == 2 else BRINE)
        mx, my, a, b = x, y0 + 1.72, 1.12, 0.74
        c.path([(mx + a * u, my + b * v) for u, v in _round()], closed=True, fill=CELL, color=SKIN, width=1.6)
        for u, v in ((-0.62, 0.05), (-0.1, 0.35), (0.12, -0.36), (0.6, 0.02)):
            c.path([(mx + u - 0.11, my + v - 0.1), (mx + u + 0.11, my + v - 0.1), (mx + u, my + v + 0.12)], closed=True, fill=SKIN, color="ink", width=0.5)
        free = places(n, (x - 1.72, y0 + 0.22, x + 1.72, top_ - 0.22), 0.4 if n == 28 else 0.62, seed=51 + k, keep=lambda u, v, mx=mx, my=my, a=a, b=b: ((u - mx) / (a + 0.24)) ** 2 + ((v - my) / (b + 0.24)) ** 2 > 1)
        for i, (u, v) in enumerate(free):
            if k == 2:
                c.circle((u, v), 0.13, n=24, fill="#94A3B8", color="ink", width=0.6)
            else:
                ion(c, u, v, 0.15, i % 2 == 0)
        words(c, x, 6.15, f"liquid {k + 1}", size="normalsize")
        words(c, x, 0.95, name, STEAM if k == 2 else BRINE)
        words(c, x, 0.45, sub, STEAM if k == 2 else BRINE)


def _round(n=60):
    import math
    return [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]
