"""Q1, Chapter 11, fig:pic-far-corners. The chances of the four corners at three distances, for both pictures."""

from _q1_11 import FIRST, FULL, H2, SECOND, figure, math, page, sheet, text

H = 2.15
PLACES = (1.4, 3.0, 8.0)
SAME = {R: H2.same_half(R, 1, 1, 0) for R in PLACES}
assert [round(100 * v) for v in SAME.values()] == [39, 16, 0]


@figure("q1-11-where-are-they-when-far", size=(FULL, H), kind="graph",
        alt="Six small sheets with four fields, at 1.4, 3 and 8 bohr. Left group, one orbital: 25 percent stands on each of the four fields at all three distances. Right group, one electron at each atom: the two fields with both electrons at one atom have 20, 8 and 0 percent, and the two others 30, 42 and 50.")
def corners(c):
    page(c, FULL, H)
    s = 1.72
    for g, (x0, name, col) in enumerate(((0.55, "both in one orbital", FIRST), (7.3, "one at each atom", SECOND))):
        text(c, x0 + 1.5 * s + 0.35, 4.85, name, col, size="small")
        for i, R in enumerate(PLACES):
            same = 0.5 if g == 0 else SAME[R]
            p = (same / 2, same / 2, (1 - same) / 2, (1 - same) / 2)
            x = x0 + i * (s + 0.36)
            assert abs(sum(p) - 1) < 1e-12
            sheet(c, x, 2.55, s, [1.12 * math.sqrt(v / 0.5) if v > 0.003 else 0 for v in p], [f"{100 * v:.0f}" for v in p], names=i == 0, color=col)
            if i:
                for t in (0, 1):
                    text(c, x + s * (0.25 + 0.5 * t), 2.55, "AB"[t], pos="below", gap=2)
            text(c, x + s / 2, 1.55, f"{R:g} bohr", size="small", gap=0)
    text(c, 6.73, 0.75, "chances in percent; electron 1 to the right, electron 2 upwards", gap=0)
