"""M1, Chapter 6, fig:gel-error-gel-is-thick-liquid. A thick liquid and a net under a light weight."""

from _m1_06 import GREY, ONE, TWO, lattice, net, page, tint, words

from chb.figlib import FULL, figure


@figure("m1-06-error-gel-is-thick-liquid", size=(FULL, 2.7), kind="drawing",
        alt="Two rows with three pictures. A block of a thick liquid gets flat under a weight and stays flat when the weight is gone. A block of a net bends a little under the same weight and is as before when the weight is gone.")
def error_gel_is_thick_liquid(c):
    page(c, FULL, 2.7)
    for r, (says, ink) in enumerate((("thick liquid", ONE), ("net", TWO))):
        y = 4.0 - 2.95 * r
        words(c, 0.2, y + 0.65, says, ink, "right")
        for k, (w, h) in enumerate([(1.5, 1.5), (3.0, 0.75), (3.0, 0.75)] if r == 0 else [(1.5, 1.5), (1.62, 1.3), (1.5, 1.5)]):
            m = 3.9 + 3.7 * k
            c.segment((m - 1.65, y - 0.03), (m + 1.65, y - 0.03), color=GREY, width=1.4)
            c.rounded_rect(m - w / 2, y, m + w / 2, y + h, 0.12 if r else 0.3, fill=tint(ink, 0.75), color=ink, width=1.1)
            if r:
                net(c, lattice((m - w / 2 + 0.15, y + 0.15, m + w / 2 - 0.15, y + h - 0.15), 4, 4, 0.04, 3), ink, ink, 0.05, 1.5, 0.7, 0.04)
            if k == 1:
                c.polygon([(m - 0.4, y + h), (m + 0.4, y + h), (m + 0.4, y + h + 0.5), (m - 0.4, y + h + 0.5)], fill=tint(GREY, 0.4), color="ink", width=1.0)
    for k, t in enumerate(("before", "with a light weight", "weight taken off")):
        words(c, 3.9 + 3.7 * k, 0.45, t)
