"""From a grain of ten micrometres to one cell of magnesium oxide in four pictures."""

from _m2_making import *

SIDE, LOW = 2.7, 1.35
WIDE = (10e-6, 400e-9, 16e-9, CELL)                    # m, the widths of the four pictures


@figure("m2-12-cells-across-a-grain", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Four squares in a row. The first is 10 micrometres wide and shows a grain. A small part of it, 400 nanometres wide, is the second square, which looks smooth. A small part of this, 16 nanometres wide, is the third square, with 38 cells in a row as a fine net. One of them is the fourth picture, 421 picometres wide: magnesium and oxide ions in turns.")
def zoom(c):
    page(c, FULL, 2.0)
    lefts = [0.25 + k * (SIDE + 0.72) for k in range(4)]
    for k, x in enumerate(lefts):
        if k < 3:
            c.polygon([(x, LOW), (x + SIDE, LOW), (x + SIDE, LOW + SIDE), (x, LOW + SIDE)], fill="white" if k == 0 else tint(MGO, 0.86), color=EDGE, width=1.0)
    grain(c, lefts[0] + SIDE / 2, LOW + SIDE / 2, SIDE / 2 - 0.03, MGO, seed=4, n=8, fill=0.86)
    x, n = lefts[2], WIDE[2] / CELL
    for k in range(1, int(n) + 1):
        a = k * SIDE / n
        c.segment((x + a, LOW), (x + a, LOW + SIDE), color=tint(MGO, 0.35), width=0.35)
        c.segment((x, LOW + a), (x + SIDE, LOW + a), color=tint(MGO, 0.35), width=0.35)
    s, x = 0.92, lefts[3] + 0.4
    y = LOW + SIDE / 2 - s
    c.polygon([(x, y), (x + 2 * s, y), (x + 2 * s, y + 2 * s), (x, y + 2 * s)], color="ink", width=1.2, dash="dashed")
    layer(c, x, y, 3, 3, s, cation="Mg2+", anion="O2-", swap=True)
    for k in range(3):
        part = max(SIDE * WIDE[k + 1] / WIDE[k], 0.10)
        px, py = lefts[k] + 0.62 * SIDE, LOW + 0.55 * SIDE
        c.polygon([(px, py), (px + part, py), (px + part, py + part), (px, py + part)], fill="ink", color="ink", width=1.0)
        to = lefts[k + 1] if k < 2 else x - 0.42
        lo, hi = (LOW, LOW + SIDE) if k < 2 else (y - 0.25, y + 2 * s + 0.25)
        c.segment((px + part, py + part), (to, hi), color=GREY, width=0.8)
        c.segment((px + part, py), (to, lo), color=GREY, width=0.8)
    for x, big, small in zip(lefts, ("10 µm", "400 nm", "16 nm", "421 pm"), ("a grain", "a part of it", "38 cells in a row", "one cell"), strict=True):
        mid = x + SIDE / 2 if big != "421 pm" else x + 0.4 + 0.92
        words(c, mid, LOW - 0.45, big)
        words(c, mid, LOW - 0.92, small, colour="mutedtext")
