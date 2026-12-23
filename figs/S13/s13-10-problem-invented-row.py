"""S13, Chapter 10, fig:tre-problem-invented-row. Two properties of seven invented elements."""

from _s13 import page

from chb.figlib import FULL, figure

SIZE = (160, 138, 121, 104, 119, 95, 91)                   # pm, invented
COST = (5.0, 7.2, 6.1, 8.9, 7.4, 11.2, 13.1)               # eV, invented
assert [i for i in range(1, 7) if SIZE[i] > SIZE[i - 1]] == [4] and [i for i in range(1, 7) if COST[i] < COST[i - 1]] == [2, 4]


@figure("s13-10-problem-invented-row", size=(FULL, 2.15), kind="graph",
        alt="Two graphs for the invented elements A to G. Radius in pm: 160, 138, 121, 104, 119, 95, 91. First price in eV: 5.0, 7.2, 6.1, 8.9, 7.4, 11.2, 13.1.")
def invented(c):
    page(c, FULL, 2.15)
    for x0, values, top, name, digits in ((0.5, SIZE, 175, "radius (pm)", 0), (7.1, COST, 14.5, "first price (eV)", 1)):
        y0, h = 0.9, 3.6
        c.arrow((x0, y0), (x0, y0 + h + 0.2), color="ink", width=0.8)
        c.segment((x0, y0), (x0 + 5.9, y0), color="ink", width=0.8)
        c.text((x0 + 0.2, y0 + h + 0.25), name, pos="right")
        pts = [(x0 + 0.5 + 0.8 * i, y0 + h * v / top * 0.93) for i, v in enumerate(values)]
        c.path(pts, color="muted", width=0.9)
        for i, ((x, y), v) in enumerate(zip(pts, values, strict=True)):
            c.circle((x, y), 0.08, color="accent", fill="accent", width=0.4)
            low = 0 < i < 6 and v < values[i - 1] and v < values[i + 1]
            c.label((x + (0.12 if i == 0 and digits == 0 else 0), y), f"{v:.{digits}f}", pos="below" if low else "above", size="footnotesize", gap=3)
            c.text((x, y0 - 0.35), "ABCDEFG"[i], pos="center", size="footnotesize")
