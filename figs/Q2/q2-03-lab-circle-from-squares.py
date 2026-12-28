"""Q2, Chapter 3, fig:bas-lab. One circle and three grids, for the lab on paper."""
from _q2_03 import BACK, FULL, INK, STRUT, cells, figure, math, page, tint


@figure("q2-03-lab-circle-from-squares", size=(FULL, 2.05), kind="drawing",
        alt="Three equal circles with a radius of 5 cm on grids with squares of 5, 2 and 1 cm. In the first and the third the centre of the circle lies on a crossing of the lines, in the second in the middle of a square. The squares are not coloured.")
def lab(c):
    page(c, FULL, 2.05)
    for k, (side, at, words) in enumerate(((5, 0, "squares of 5 cm"), (2, 0.5, "squares of 2 cm"), (1, 0, "squares of 1 cm"))):
        s, x, y = 0.35, 2.2 + 4.55 * k, 2.95
        n = len(cells(side, at=at))
        assert n == {5: 4, 2: 21, 1: 80}[side]
        m = math.ceil(5.5 / side) if side != 5 else 1
        ticks = [(i - at) * side for i in range(-m, m + 2) if abs((i - at) * side) <= 5.6]
        lo, hi = min(ticks), max(ticks)
        c.polygon([(x + s * a, y + s * b) for a, b in ((lo, lo), (hi, lo), (hi, hi), (lo, hi))], color=None, fill=tint(INK, 0.98), layer=BACK)
        for t in ticks:
            c.segment((x + s * t, y + s * lo), (x + s * t, y + s * hi), color="muted", width=0.5)
            c.segment((x + s * lo, y + s * t), (x + s * hi, y + s * t), color="muted", width=0.5)
        c.circle((x, y), 5 * s, color=INK, width=1.6)
        c.point((x, y), color=INK, r=1.6)
        c.text((x, 0.5), STRUT + words)
