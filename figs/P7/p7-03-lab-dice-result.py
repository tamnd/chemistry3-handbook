"""P7, Chapter 3, fig:com-lab-dice-result. One simulated run of twenty moments."""

from _p7 import ANION, STRUT, page, tint
from _p7_03_dice import count, mark, run, sheet

from chb.figlib import FULL, figure

LONG = (5.7, 8.1, 6.2)
RUN = run()


@figure("p7-03-lab-dice-result", size=(FULL, 2.6), kind="drawing",
        alt="Left: a sheet with three minus and two plus signs, one minus in ring 1. Middle: the same sheet with a hundred signs of twenty moments. Right: "
            "bars of the surplus in the rings 1, 2 and 3: 6, 6 and 8 in this run, and 5.7, 8.1 and 6.2 in the long run.")
def result(c):
    page(c, FULL, 2.6)
    a, y = 0.68, 5.3
    place = sheet(c, 0.4, y, a, numbers=False)
    for sign, r, k in RUN[0]:
        mark(c, *place(r, k), sign, r=0.13, width=1.6)
    c.text((0.4 + 3 * a, y + 0.45), STRUT + "one moment")
    place = sheet(c, 5.0, y, a, numbers=False)
    seen = {}
    for moment in RUN:
        for sign, r, k in moment:
            seen.setdefault((r, k), []).append(sign)
    for (r, k), signs in seen.items():
        px, py = place(r, k)
        wide = 3 if len(signs) > 4 else 2
        rows = -(-len(signs) // wide)
        assert rows <= 3
        for n, sign in enumerate(sorted(signs)):
            mark(c, px + 0.2 * (n % wide - (wide - 1) / 2), py - 0.2 * (n // wide - (rows - 1) / 2), sign, r=0.07, width=0.9)
    c.text((5.0 + 3 * a, y + 0.45), STRUT + "twenty moments")
    surplus = [m - p for m, p in count(RUN)]
    assert surplus == [6, 6, 8]
    x0, y0, k = 10.0, y - 6 * a, 0.42
    c.segment((x0 - 0.1, y0), (x0 + 3.2, y0), width=0.8)
    for n in range(3):
        for off, v, fill in ((0.05, surplus[n], tint(ANION, 0.35)), (0.47, LONG[n], "white")):
            x = x0 + 1.06 * n + off
            c.path([(x, y0), (x + 0.38, y0), (x + 0.38, y0 + k * v), (x, y0 + k * v)], closed=True, color=ANION, width=0.9, fill=fill)
            c.text((x + 0.19, y0 + k * v), f"{v:g}", pos="above", gap=2)
        c.text((x0 + 1.06 * n + 0.45, y0 - 0.3), STRUT + f"ring {n + 1}")
    c.text((x0 + 1.55, y + 0.45), STRUT + "surplus of minus")
    for px, words, fill in ((5.2, "this run, simulated", tint(ANION, 0.35)), (9.6, "the long run", "white")):
        c.path([(px, 0.32), (px + 0.3, 0.32), (px + 0.3, 0.62), (px, 0.62)], closed=True, color=ANION, width=0.9, fill=fill)
        c.text((px + 0.4, 0.47), STRUT + words, pos="right", gap=0)
