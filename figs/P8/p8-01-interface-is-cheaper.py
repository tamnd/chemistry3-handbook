from _p8 import ATTRACT, EDGE, FILL, GREY, OIL, OILEDGE, STRUT, WATER, around, ball, page, row

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-01-interface-is-cheaper", size=(FULL, 2.7), kind="particles",
        alt="Yellow oil molecules above, blue water molecules below. A dark water molecule in the top row of the water has blue lines "
            "to four water neighbours and two dashed grey lines to the oil molecules above it.")
def cheaper(c):
    page(c, FULL, 2.7)
    s = 0.98
    at = row(9, 7, s, 0.6, 0.6, 0.04, 9)
    lift = 0.12
    at = {(i, j): (x, y + (lift if j > 3 else 0)) for (i, j), (x, y) in at.items()}
    me = (4, 3)
    for (i, j), (x, y) in at.items():
        if j > 3:
            ball(c, x, y, 0.4, OIL, 0.45, edge=OILEDGE)
        else:
            ball(c, x, y, 0.4, WATER, 0.12 if (i, j) == me else 0.78, edge=EDGE)
    for b in around(*me):
        oil = b[1] > 3
        c.segment(at[me], at[b], color=OILEDGE if oil else ATTRACT, width=1.6 if oil else 2.0, dash="dashed" if oil else "solid",
                  layer=FILL + 40)
    y = 0.6 + 3.5 * s * 0.866 + lift / 2
    c.segment((0.1, y), (9.6, y), color=GREY, width=0.8, dash="dotted")
    c.text((9.8, y), STRUT + "common edge", pos="right", color=GREY, gap=2)
    c.text((9.8, y + 2.1), STRUT + "oil", pos="right", color=OILEDGE, gap=2)
    c.text((9.8, y - 2.2), STRUT + "water", pos="right", color=EDGE, gap=2)
    c.text((9.8, y + 1.0), STRUT + "dashed: a weaker pair,", pos="right", gap=2)
    c.text((9.8, y + 0.55), STRUT + "but not an empty side", pos="right", gap=2)
