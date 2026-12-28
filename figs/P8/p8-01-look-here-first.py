from _p8 import ATTRACT, EDGE, GREY, REPEL, STRUT, WATER, around, ball, page, row

from chb.figlib import FILL, FULL, figure

COLOURS = "real"


@figure("p8-01-look-here-first", size=(FULL, 2.6), kind="particles",
        alt="Rows of round molecules with air above them. A dark one deep inside has six blue lines to its neighbours. A dark one in "
            "the top row has four blue lines and two dashed orange lines that go up into the air and end at nothing.")
def look_here_first(c):
    page(c, FULL, 2.6)
    s = 0.98
    at = row(9, 5, s, 0.55, 0.6, 0.05, 4)
    inside, edge = (6, 2), (2, 4)
    for place, (x, y) in at.items():
        ball(c, x, y, 0.4, WATER, 0.12 if place in (inside, edge) else 0.78, edge=EDGE)
    for a in (inside, edge):
        for b in around(*a):
            x, y = at[a]
            if b in at:
                c.segment((x, y), at[b], color=ATTRACT, width=2.0, layer=FILL + 40)
            else:
                k = 1 if b[0] * 2 + b[1] % 2 > a[0] * 2 + a[1] % 2 else -1
                c.segment((x + 0.2 * k, y + 0.35), (x + 0.6 * k, y + 1.04), color=REPEL, width=1.4, dash="dashed")
    c.segment((6.6, 4.62), (9.6, 4.62), color=EDGE, width=0.7, dash="dotted")
    c.text((9.8, 4.62), STRUT + "air above this line", pos="right", color=GREY, gap=0)
    x, y = at[edge]
    c.text((x + 0.75, y + 1.35), STRUT + "at the edge: four neighbours, two are missing", pos="right", gap=0)
    c.segment((9.9, 2.3), (at[inside][0] + 1.4, 2.3), color="muted", width=0.5, layer=FILL + 45)
    c.text((9.9, 2.3), STRUT + "inside: six neighbours", pos="right", gap=2)
