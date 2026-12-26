"""O3, Chapter 6: misconception in a bottle."""

from _o3_06 import CENTRE, GREY, MARK, PASS, WATER, lines, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-06-misconception-in-a-bottle", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two bottles. The left one stands in a box of ice and holds a coloured solid; its label says intermediate. The right one has a label that says transition state, and it is empty.")
def misconception_in_a_bottle(c):
    page(c, FULL, 2.4)
    for x, colour, rows in ((3.9, CENTRE, ["inter-", "mediate"]), (9.7, PASS, ["transition", "state"])):
        if colour == CENTRE:
            for u, v, w in ((-1.95, 0.95, 0.9), (-1.6, 1.65, 0.75), (1.1, 0.95, 0.9), (1.0, 1.7, 0.7), (-1.05, 0.72, 0.6), (0.55, 0.7, 0.5)):
                c.polygon([(x + u, v), (x + u + w, v), (x + u + w, v + 0.62 * w), (x + u, v + 0.62 * w)], fill=tint(WATER, 0.8), color=tint(WATER, 0.4), width=0.8)
            c.polygon([(x - 0.9, 1.15), (x + 0.9, 1.15), (x + 0.9, 1.75), (x + 0.45, 1.95), (x - 0.2, 1.8), (x - 0.9, 1.9)], fill=tint(CENTRE, 0.35), color=None)
        c.path([(x - 0.45, 5.0), (x - 0.45, 4.45), (x - 0.95, 4.0), (x - 0.95, 1.1), (x + 0.95, 1.1), (x + 0.95, 4.0), (x + 0.45, 4.45), (x + 0.45, 5.0)], color="ink", width=1.5, layer=MARK)
        c.polygon([(x - 0.55, 5.0), (x + 0.55, 5.0), (x + 0.55, 5.45), (x - 0.55, 5.45)], fill=tint(GREY, 0.4), color="ink", width=1.0)
        c.polygon([(x - 0.93, 2.3), (x + 0.93, 2.3), (x + 0.93, 3.6), (x - 0.93, 3.6)], fill="white", color=colour, width=1.0, layer=MARK)
        lines(c, x, 2.95, rows)
    words(c, 3.9, 0.3, "it rests in the cold")
    words(c, 9.7, 0.3, "nothing in it")
