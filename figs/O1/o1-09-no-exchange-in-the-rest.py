"""O1, Chapter 9, fig:eli-no-exchange. (2-Bromoethyl)benzene in heavy alcohol: what a proton that goes back and forth would do, and what was found."""

from _o1_09 import CENTRE, GO, RIGHT, WRONG, cross, hook, mark, page, put_sk, tint, way, words

from chb.figlib import FULL, figure


@figure("o1-09-no-exchange-in-the-rest", size=(FULL, 2.45), kind="drawing",
        alt="Three boxes. Left: at the start, three molecules of (2-bromoethyl)benzene in alcohol with D on the oxygen. Upper right: if the proton came back, "
            "two of the bromide molecules that are left would carry a D; this box has a cross. Lower right: found, the bromide that is left carries no D; "
            "this box has a check mark.")
def no_exchange(c):
    page(c, FULL, 2.45)
    def box(x0, y0, x1, y1, colour):
        c.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint(colour, 0.93), color=colour, width=0.9)
    box(0.2, 1.0, 4.5, 5.2, CENTRE)
    for y in (4.45, 3.1, 1.75):
        put_sk(c, "2-bromoethylbenzene", 0.55, y, 0.55)
    words(c, 2.35, 5.65, "start")
    words(c, 2.35, 0.55, "in alcohol with O-D", "mutedtext")
    way(c, 4.8, 3.1, 0.8)
    words(c, 5.2, 3.5, "half way", "mutedtext")
    for y, colour, heavy in ((4.7, WRONG, True), (1.5, RIGHT, False)):
        box(6.0, y - 1.05, 12.3, y + 0.85, colour)
        for k, x in enumerate((6.25, 9.35)):
            d, at = put_sk(c, "2-bromoethylbenzene", x, y + (0.12 if heavy else -0.1), 0.55)
            if heavy:
                p = at(3) + [0, 0.48] if at(3)[1] > at(2)[1] else at(3) + [0, -0.48]
                c.segment(at(3), at(3) + 0.6 * (p - at(3)), color=GO, width=1.1)
                mark(c, p, GO, 0.2)
                c.label(p, r"\mathrm{D}", pos="center", color=GO)
        (cross if heavy else hook)(c, 12.85, y - 0.1, 0.22)
    words(c, 6.0, 5.85, "if the proton went back and forth", WRONG, "right")
    words(c, 6.0, 2.65, "found: the bromide that is left has no D", RIGHT, "right")
