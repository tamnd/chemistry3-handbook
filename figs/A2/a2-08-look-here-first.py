"""A2, Chapter 8, fig:cpl-look-here. One hydrogen of a CH3 group and its two neighbours, each a small magnet."""

from _a2_08 import DOWN, FULL, GREY, PROTON, STRUT, UP, figure, listener, neighbour, page


@figure("a2-08-look-here-first", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="Two carbon atoms joined by a bond. On the left one sits an empty blue ring, the hydrogen we listen to, and two pale rings. On the right one "
            "sit two coins, one with an arrow up and one with an arrow down. Bent arrows lead from the two coins to the blue ring.")
def look(c):
    page(c, FULL, 2.3)
    left, right = (4.6, 2.3), (8.6, 2.3)
    mine, near = (3.9, 4.2), ((9.3, 4.2), (10.55, 1.65))
    c.segment(left, right, color="ink", width=2.0)
    for q, p in ((mine, left), ((2.65, 1.65), left), ((4.6, 0.55), left), (near[0], right), (near[1], right)):
        c.segment(p, q, color="ink", width=1.4)
    c.segment(right, (8.6, 0.6), color="ink", width=1.4)
    c.text((8.6, 0.3), STRUT + "ring", color=GREY)
    for p in (left, right):
        c.circle(p, 0.42, color="ink", fill="white", width=1.2)
        c.text(p, STRUT + "C")
    for p in ((2.65, 1.65), (4.6, 0.55)):
        c.circle(p, 0.3, color=GREY, fill="white", width=1.0)
        c.text(p, STRUT + "H", color=GREY)
    listener(c, *mine, 0.42)
    neighbour(c, *near[0], True, 0.42)
    neighbour(c, *near[1], False, 0.42)
    c.path([(8.75, 4.55), (7.7, 5.15), (6.6, 5.3), (5.5, 5.15), (4.45, 4.55)], color=UP, width=1.4, arrow="->", smooth=True, dash="dashed")
    c.text((6.6, 5.4), STRUT + "a little more, or a little less?", pos="above", gap=0)
    c.path([(10.25, 2.15), (9.2, 3.25), (7.0, 3.95), (4.6, 4.05)], color=DOWN, width=1.4, arrow="->", smooth=True, dash="dashed")
    c.text((3.3, 4.6), STRUT + "we listen", color=PROTON, pos="left", gap=0)
    c.text((3.3, 4.15), STRUT + "to this one", color=PROTON, pos="left", gap=0)
    c.text((11.2, 3.35), STRUT + "two small")
    c.text((11.2, 2.9), STRUT + "magnets")
