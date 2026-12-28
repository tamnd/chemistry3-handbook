"""Q2, Chapter 11, fig:chg-lab-map. The invented map of the rain, 30 fields, a river with one bridge and three districts."""

from _q2_11 import FIELD, FULL, HYBRID, MARK, SMALL, page, rect, tint, words

from chb.figlib import figure


@figure("q2-11-lab-cut-a-cake", size=(FULL, 3.35), kind="map",
        alt="A map of six by five square fields, each with a number. Town A in the second column and second row, town B in the fifth column and first row, town C in the fifth "
            "column and fourth row. A river runs from top to bottom after the second column with a bridge in the fourth row. Dashed lines are the borders of three districts.")
def fig(c):
    page(c, FULL, 3.35)
    rain = ((2, 3, 5, 8, 6, 3), (3, 6, 9, 9, 5, 2), (4, 8, 7, 4, 3, 2), (3, 5, 4, 2, 2, 4), (1, 2, 2, 1, 3, 5))
    town, law = {"A": (1, 1), "B": (4, 0), "C": (4, 3)}, ("AAAABB", "AAAABB", "AAACBB", "AACCCC", "AACCCC")
    assert sum(map(sum, rain)) == 123
    x0, y1, w = 0.4, 8.2, 1.52
    spot = lambda col, row: (x0 + w * col, y1 - w * row)  # noqa: E731
    for r in range(5):
        for k in range(6):
            x, y = spot(k, r)
            rect(c, x, y - w, x + w, y, color="#9CA3AF", width=0.6)
            words(c, x + 0.32, y - 0.34, str(rain[r][k]))
            c.circle((x + w / 2, y - w / 2), 0.03, color=None, fill="ink")
            for a, b, p, q in ((k + 1, r, (k + 1, r), (k + 1, r + 1)), (k, r + 1, (k, r + 1), (k + 1, r + 1))):
                if a < 6 and b < 5 and law[r][k] != law[b][a]:
                    c.segment(spot(*p), spot(*q), color=FIELD, width=1.8, dash="dashed", layer=MARK)
    rect(c, *spot(0, 5), *spot(6, 0), width=1.2)
    x = spot(2, 0)[0]
    for a, b in ((0, 3), (4, 5)):
        c.path([(x - 0.07, spot(0, a)[1]), (x + 0.07, spot(0, a)[1]), (x + 0.07, spot(0, b)[1]), (x - 0.07, spot(0, b)[1])], closed=True, color=HYBRID, width=0.8, fill=tint(HYBRID, 0.4))
    x, y = spot(2, 3)
    for h in (0.45, 0.95):
        c.segment((x - 0.4, y - h - 0.05), (x + 0.4, y - h - 0.05), width=1.3)
    for n, (k, r) in town.items():
        x, y = spot(k, r)
        c.circle((x + w / 2, y - w / 2), 0.36, width=1.2, fill="white", layer=MARK)
        words(c, x + w / 2, y - w / 2, n)
    for i, (n, s) in enumerate((("A", "Ahm"), ("B", "Bel"), ("C", "Cor"))):
        c.circle((10.4, 7.6 - 0.95 * i), 0.36, width=1.2)
        words(c, 10.4, 7.6 - 0.95 * i, n)
        words(c, 11.0, 7.6 - 0.95 * i, s, pos="right", gap=0)
    c.segment((10.05, 4.6), (10.85, 4.6), color=HYBRID, width=3.6)
    words(c, 11.0, 4.6, "river", pos="right", gap=0)
    for h in (0.12, -0.12):
        c.segment((10.05, 3.8 + h), (10.85, 3.8 + h), width=1.3)
    words(c, 11.0, 3.8, "bridge", pos="right", gap=0)
    c.segment((10.05, 3.0), (10.85, 3.0), color=FIELD, width=1.8, dash="dashed")
    words(c, 11.0, 3.0, "border", pos="right", gap=0)
    words(c, 10.05, 1.9, "numbers:", pos="right", gap=0, size=SMALL)
    words(c, 10.05, 1.45, "rain in millimetres", pos="right", gap=0, size=SMALL)
