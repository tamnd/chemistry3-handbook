"""F7, Chapter 14, fig:flx-twelve. The six exchanges of three hydrogen atoms, without and with the inversion of all particles."""

from _f7_14 import SAME, TURN, page, polar, square, tint

from chb.figlib import FULL, elements, figure

EXCHANGE = {"E": (1, 2, 3), "(123)": (3, 1, 2), "(132)": (2, 3, 1), "(12)": (2, 1, 3), "(13)": (3, 2, 1), "(23)": (1, 3, 2)}      # which atom is now at place 1, 2, 3
PLACE = (90, 210, 330)


def hand(order, star):
    """+1 when the numbers rise against the clock for an eye on the side of the nitrogen atom."""
    a, b, d = order
    return (1 if (a, b, d) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)) else -1) * (-1 if star else 1)


@figure("f7-14-twelve-moves-of-ammonia", size=(FULL, 3.1), kind="drawing",
        alt="Twelve small pictures of ammonia seen along its axis in two rows. In the upper row, without the star, the nitrogen atom is in front and the numbers of the hydrogen atoms are exchanged: E, (123), (132), (12), (13), (23). In the lower row, with the star, the triangle stands upside down and the nitrogen atom is behind. Six fields are grey: E, (123) and (132) without the star, and (12), (13) and (23) with it.")
def twelve(c):
    page(c, FULL, 3.1)
    grey = 0
    for j, star in enumerate((False, True)):
        y = 5.55 - 3.75 * j
        c.text((0.15, y + 1.75), "with the star: every atom goes to the opposite side, and N is behind" if star else "without the star: N is in front", size="small", pos="right", gap=0,
               color="mutedtext")
        for i, (name, order) in enumerate(EXCHANGE.items()):
            m = (1.2 + 2.21 * i, y + 0.15)
            stiff = hand(order, star) == 1
            grey += stiff
            square(c, (m[0] - 1.06, y - 1.75), (m[0] + 1.06, y + 1.4), color="light", fill=tint(SAME, 0.72) if stiff else "white", width=1.0)
            ends = [polar(0.78, a + (180 if star else 0), m) for a in PLACE]
            if star:
                c.circle(m, 0.2, color=SAME, fill="white", width=0.9, dash="dashed")
            for p in ends:
                c.segment(m, p, width=1.4)
            for p, n in zip(ends, order, strict=True):
                c.circle(p, 0.22, color="ink", fill="white", width=0.9)
                c.text(p, str(n), size="small")
            if not star:
                elements.atom(c, m, "N", 0.24)
            c.text((m[0], y - 1.4), "star" if star and name == "E" else name + ("*" if star else ""), size="small", color=TURN if name != "E" or star else "ink")
    assert grey == 6
