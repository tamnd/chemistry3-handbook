"""P1, Chapter 10, fig:lew-lab-coins. The game for nitrogen: ten coins, two moves."""

from _p1_10 import MARK, Dots

from chb.figlib import FULL, figure, tint

R = 0.15
TABLES = [Dots([("N", 0, 0), ("N", 1, 0)], {(0, 1): b}, [a, d]) for a, b, d in ((4, 1, 4), (2, 2, 4), (2, 3, 2))]
assert [t.electrons for t in TABLES] == [10, 10, 10]
assert [(t.around(0), t.around(1)) for t in TABLES] == [(6, 6), (6, 8), (8, 8)] and TABLES[2].full
GOLD = "#B58A2A"


@figure("p1-10-lab-coins", size=(FULL, 1.95), kind="drawing",
        alt="Three tables with two letters N and ten coins in pairs. First table: one pair between the letters and two pairs at the side of "
            "each; the counts are 6 and 6. Second table: two pairs between, one pair left at the first N; the counts are 6 and 8. Third "
            "table: three pairs between, one pair at each side; the counts are 8 and 8.")
def coins(c):
    c.fixed = 1.0

    def pair(x, y, upright, new=False):
        for s in (-1, 1):
            p = (x, y + 0.18 * s) if upright else (x + 0.18 * s, y)
            c.circle(p, R, n=36, width=1.5 if new else 0.8, color=MARK if new else GOLD, fill=tint(MARK if new else GOLD, 0.6), layer=3)

    for k, t in enumerate(TABLES):
        x, half = 1.95 + 4.75 * k, 0.8
        c.polygon([(x - 1.9, -1.0), (x + 1.9, -1.0), (x + 1.9, 1.2), (x - 1.9, 1.2)], width=0.8, color="muted", fill="white")
        for s, i in ((-1, 0), (1, 1)):
            c.text((x + s * half, 0), "N", pos="center")
            c.text((x + s * half, -1.4), f"counts {t.around(i)}", pos="center")
            pair(x + s * (half + 0.45), 0, True)
            if t.lone[i] == 4:
                pair(x + s * half, 0.55, False)
        b = t.bonds[(0, 1)]
        for j in range(b):
            y = 0.42 * (j - (b - 1) / 2)
            pair(x, y, False, new=k > 0 and j == b - 1)
        if k < 2:
            c.arrow((x + 2.05, 0.1), (x + 2.7, 0.1), width=1.3)
            c.text((x + 2.375, 0.4), "move", pos="center", size="scriptsize")
        c.text((x, 1.5), ("one pair shared", "two pairs", "three pairs")[k], pos="center", color=MARK)
