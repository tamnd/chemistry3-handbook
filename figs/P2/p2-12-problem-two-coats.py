"""P2, Chapter 12, fig:cor-problem-two-coats. Two scratched coats with nothing that moves, for a problem."""

from _p2_12 import COPPER, IRON, WATER, ZINC, plate

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them


@figure("p2-12-problem-two-coats", size=(FULL, 1.9), kind="drawing",
        alt="Two pieces of iron, each with a coat that has a scratch down to the iron, and a drop of water over the scratch. P "
            "has a coat of zinc and Q a coat of copper. No ion and no electron is drawn.")
def coats(c):
    for x, letter, metal, colour in ((0, "P", "zinc", ZINC), (8.2, "Q", "copper", COPPER)):
        top = [(x - 2.7 + 5.4 * i / 60, 1.75 * (1 - (i / 30 - 1) ** 2) ** 0.6) for i in range(61)]
        c.path(top, closed=True, color=None, fill=tint(WATER, 0.72), layer=BACK)
        c.path(top, color=WATER, width=1.2)
        plate(c, x - 3.5, -1.75, x + 3.5, -0.5, IRON, 0.5, width=0.8)
        c.path([(x - 0.8, 0.01), (x + 0.8, 0.01), (x + 0.8, -0.5), (x - 0.8, -0.5)], closed=True, color=None,
               fill=tint(WATER, 0.72), layer=BACK)
        for s in (-1, 1):
            c.path([(x + s * 3.5, 0), (x + s * 0.8, 0), (x + s * 0.8, -0.5), (x + s * 3.5, -0.5)], closed=True, width=0.7,
                   fill=tint(colour, 0.25))
        c.text((x - 3.2, 1.35), letter)
        c.text((x - 2.6, -0.26), metal, size="footnotesize", color="white")
        c.text((x, -1.15), "iron", size="footnotesize")
        c.text((x, 0.8), "water", size="footnotesize")
