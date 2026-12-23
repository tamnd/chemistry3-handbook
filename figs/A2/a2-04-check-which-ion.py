"""A2, Chapter 4, fig:frg-check-which-ion. Two cuts through ethanal and four pieces with empty circles."""

from _a2_04 import FULL, GREY, LOST, PAPER, figure, page, tex, words


@figure("a2-04-check-which-ion", size=(FULL, 2.4), aspect="auto", kind="mechanism",
        alt="At the left ethanal with a plus: a methyl group, a carbon atom with a double bond to oxygen, and a hydrogen atom. Cut 1 goes "
            "between the two carbon atoms, cut 2 between carbon and the hydrogen atom. At the right each cut has its two pieces in "
            "two boxes, and beside each piece stand an empty circle for its charge and an empty line for its number.")
def which(c):
    page(c, FULL, 2.4)
    x, y = 1.05, 2.8
    words(c, x, y, tex("CH3"))
    words(c, x + 1.55, y, "C")
    words(c, x + 2.95, y, "H")
    words(c, x + 1.55, y + 1.3, "O")
    c.segment((x + 0.35, y), (x + 1.35, y), color="ink", width=1.0)
    c.segment((x + 1.75, y), (x + 2.75, y), color="ink", width=1.0)
    for d in (-0.06, 0.06):
        c.segment((x + 1.55 + d, y + 0.25), (x + 1.55 + d, y + 1.05), color="ink", width=1.0)
    for k, cx in enumerate((x + 0.85, x + 2.25)):
        c.segment((cx, y - 0.65), (cx, y + 0.65), color=LOST, width=1.4, dash="densely dashed")
        words(c, cx, y - 0.95, f"cut {k + 1}", colour=LOST)
    words(c, 2.6, 5.3, "one charge, not yet given")
    c.arrow((4.6, 3.6), (5.4, 4.3), color=GREY, width=1.1)
    c.arrow((4.6, 2.2), (5.4, 1.6), color=GREY, width=1.1)
    for y, k, pair in ((4.4, 1, ("CH3", "CHO")), (1.5, 2, ("CH3CO", "H"))):
        words(c, 6.1, y, f"cut {k}", colour=LOST)
        for x0, name in zip((6.9, 10.3), pair, strict=True):
            c.rounded_rect(x0, y - 0.95, x0 + 3.0, y + 0.95, 0.12, color=GREY, width=0.8, fill=PAPER)
            words(c, x0 + 1.05, y + 0.38, tex(name), size="normalsize")
            c.circle((x0 + 2.35, y + 0.38), 0.3, color="ink", width=1.0, fill="white")
            words(c, x0 + 0.85, y - 0.5, "peak at")
            c.segment((x0 + 1.6, y - 0.68), (x0 + 2.65, y - 0.68), color="ink", width=0.6)
        words(c, 10.1, y, "+")
