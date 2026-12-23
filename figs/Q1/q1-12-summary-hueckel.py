"""Q1, Chapter 12, fig:huc-summary. From the drawing to the table, the levels and the map, for butadiene."""

from _q1_12 import CARBON, FULL, SQUARE, STRUT, atoms, card, chain, cloud, levels, lines, matrix, np, num, page, put, solve, sticks, table, zigzag

from chb.figlib import figure


@figure("q1-12-summary-hueckel", size=(FULL, 2.45), kind="drawing",
        alt="Four cards with arrows between them. The drawing of butadiene; its table with four rows of zeros and ones; its levels at 1.618, 0.618, minus 0.618 and minus 1.618 with four electrons; and "
            "the map with thick and thin bonds, 0.894, 0.447 and 0.894, and one electron at each atom.")
def way(c):
    page(c, FULL, 2.45)
    _, _, _, total, q, p = cloud(4, chain(4), 4)
    assert round(total, 3) == 4.472 and np.allclose(q, 1) and [round(v, 3) for v in p.values()] == [0.894, 0.447, 0.894]
    names = ("the drawing", "the table", "the levels", "the map")
    for i, name in enumerate(names):
        x = 1.7 + 3.35 * i
        card(c, x - 1.45, 0.3, x + 1.45, 5.95, color="light")
        c.text((x, 5.5), STRUT + name)
        if i < 3:
            c.arrow((x + 1.47, 3.1), (x + 1.88, 3.1), color="ink", width=1.4)
    pts = put(zigzag(4), (1.7, 3.1), 0.88)
    sticks(c, pts, chain(4), [(0, 1), (2, 3)], width=1.7, gap=0.13)
    table(c, 5.05 - 0.84, 4.25, matrix(4, chain(4)), cell=0.5)
    levels(c, 8.15, 3.35, 0.95, solve(4, chain(4))[0], 4, w=0.8, h=0.42, names=num)
    pts = put(zigzag(4), (11.75, 3.1), 0.88)
    for (a, b), v in p.items():
        c.segment(pts[a], pts[b], color=SQUARE, width=7 * v)
        m = ((pts[a][0] + pts[b][0]) / 2, (pts[a][1] + pts[b][1]) / 2)
        c.label(m, f"{v:.2f}", pos="above" if a != 1 else "below", gap=9, size="footnotesize", tick=True)
    atoms(c, pts, 0.13, CARBON)
    for x, words in ((1.7, ("who sits next", "to whom?")), (5.05, ("zeros and", "ones")), (8.4, ("fill from", "below")), (11.75, ("charge and", "bonds"))):
        lines(c, x, 1.05, *words, size="footnotesize", color="muted")
