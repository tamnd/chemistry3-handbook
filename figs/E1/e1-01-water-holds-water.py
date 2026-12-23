"""E1, Chapter 1, fig:soa-water-holds-water. Molecules of water beside a drop of oil, and the places where each holds on to another."""

from _e1 import dots, page
from _e1_01 import FAT, STRUT, h2o, polar, tint

from chb.figlib import FILL, FULL, figure

COLS, ROWS, STEP = 7, 4, 1.15
X0, Y0 = 0.75, 1.35


def gives(i, j):
    """The two directions in which the molecule at column i and row j has its hydrogen atoms. Rows and columns take
    turns, so each line between two neighbours has one hydrogen."""
    return (1 if j % 2 else -1), (1 if i % 2 else -1)


@figure("e1-01-water-holds-water", size=(FULL, 2.55), kind="particles",
        alt="Molecules of water in rows, with dashed lines between neighbours, and at the right the edge of a drop of oil. A marked molecule in the "
            "middle has four dashed lines to four partners. A marked molecule at the edge has three partners, and no water stands on its side to the oil.")
def water_holds_water(c):
    page(c, FULL, 2.55)
    edge = X0 + (COLS - 1) * STEP + 0.62
    c.path([(edge, 0.55), (13.4, 0.55), (13.4, 5.6), (edge, 5.6)], closed=True, color=FAT, width=0.9, fill=tint(FAT, 0.72), layer=FILL)
    for q in dots(lambda x, y: True, edge + 0.15, 0.65, 13.3, 5.5, 0.34):
        c.circle(q, 0.02, color=FAT, fill=FAT, width=0.2, layer=FILL)
    at = {(i, j): (X0 + STEP * i, Y0 + STEP * j) for i in range(COLS) for j in range(ROWS)}
    partners = dict.fromkeys(at, 0)
    for (i, j), p in at.items():
        for q in ((i + 1, j), (i, j + 1)):
            if q in at:
                partners[i, j] += 1
                partners[q] += 1
                c.segment(p, at[q], color="ink", width=0.9, dash="dashed", layer=FILL)
        dx, dy = gives(i, j)
        h2o(c, p, {(1, 1): 45, (-1, 1): 135, (-1, -1): 225, (1, -1): 315}[dx, dy])
    inside, side = (3, 2), (COLS - 1, 1)
    assert partners[inside] == 4 and partners[side] == 3
    for k, words in ((inside, "four partners"), (side, "three, and no water here")):
        c.circle(at[k], 0.5, color="#1D4ED8", width=1.2)
        if k == inside:
            c.segment(polar(at[k], 60, 0.5), (at[k][0] + 0.72, 5.2), color="#1D4ED8", width=0.8)
            c.text((at[k][0] + 0.72, 5.42), STRUT + words, color="#1D4ED8", halo=True)
        else:
            c.segment((at[k][0] + 0.5, at[k][1]), (at[k][0] + 1.0, at[k][1]), color="#1D4ED8", width=0.8)
            c.text((at[k][0] + 1.05, at[k][1]), STRUT + words, pos="right", color="#1D4ED8", halo=True, gap=0)
    c.text((3.9, 0.25), STRUT + "water: red is oxygen, white is hydrogen", color="mutedtext")
    c.text((10.9, 4.7), "oil", halo=True)
    c.text((10.9, 0.25), STRUT + "not to scale", color="mutedtext")
