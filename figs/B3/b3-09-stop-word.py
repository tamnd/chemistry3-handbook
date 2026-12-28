"""B3, Chapter 9, fig:rbs-stop. At a stop word a protein comes into place A, in the shape of a transfer RNA. It lets water in, and water cuts the chain off."""

from _b3 import GREY, PROTEIN, page, tint
from _b3_01 import lines, panel, words
from _b3_09 import ONE, balls, message, place, ribosome, smooth, trna
from chb.figlib import FULL, figure

WATER = "#0369A1"
TEXT = "AACUAGACG"                                        # the last word and the stop word of the insulin message, and three letters more
FORM = [(-0.55, 0.42), (-0.42, 1.2), (-0.28, 1.9), (-0.62, 2.35), (-0.78, 2.62), (-0.5, 2.8), (0.1, 2.55), (0.42, 1.9), (0.5, 1.1), (0.55, 0.42)]


def machine(c, x, y, s, cut):
    ribosome(c, x, y, s)
    message(c, x, y, TEXT, 0, frames=True, faded=(6, 7, 8))
    p = trna(c, x, y, "P", "AAC", s, ONE)
    u = place(x, "A")
    c.polygon([(u + s * a, y + s * b) for a, b in smooth(FORM)], fill=tint(PROTEIN, 0.65), color=PROTEIN, width=1.2)
    inks = [ONE, GREY, GREY, GREY, GREY]
    if cut:
        balls(c, p[0] - 0.95, p[1] + 1.05, 5, inks, 0.36, 0.16)
        c.arrow((p[0] - 0.15, p[1] + 0.35), (p[0] - 0.65, p[1] + 0.85), color="#475569", width=1.4)
    else:
        balls(c, p[0], p[1] + 0.17, 5, inks, 0.36, 0.16)
    return p


@figure("b3-09-stop-word", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two pictures of a ribosome with the stop word U A G in place A. Left, a protein in the shape of a transfer RNA stands in place A and its tip reaches the end of the chain. Right, water has cut the chain off, and the chain leaves.")
def stop(c):
    page(c, FULL, 3.0)
    for k, title in enumerate(("a protein comes", "water cuts the chain off")):
        x0 = 0.1 + 6.7 * k
        panel(c, x0, 0.1, x0 + 6.5, 7.5, GREY, 0.985)
        words(c, x0 + 3.25, 7.1, title)
        p = machine(c, x0 + 2.75, 1.45, 0.98, k == 1)
        if k:
            c.circle((p[0] + 0.1, p[1] + 0.25), 0.15, fill=tint(WATER, 0.3), color=WATER, width=0.9)
            words(c, p[0] + 0.4, p[1] + 0.35, "water", "right", WATER)
            words(c, x0 + 0.95, 6.35, "chain")
        else:
            lines(c, x0 + 5.1, 6.35, ["release", "factor"], colour=PROTEIN)
            c.segment((x0 + 4.9, 5.7), (x0 + 4.4, 4.1), color=PROTEIN, width=0.9)
