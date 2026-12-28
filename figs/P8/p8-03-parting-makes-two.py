from _p8_03 import EDGE, GLASS, GREY, METAL, PULL, STRUT, WATER, box, page

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-03-parting-makes-two", size=(FULL, 2.65), kind="drawing",
        alt="Two rows. Above, a block of water lies on a solid, and an arrow leads to the same two blocks with air between them. One "
            "interface has become two surfaces. Below, one block of water is parted, and two surfaces of water appear.")
def parting(c):
    page(c, FULL, 2.65)
    for y, lower, words, name in ((3.75, GLASS, "solid", r"\gamma_\mathrm{sl}"), (0.35, WATER, "water", "")):
        k = 0.6 if lower == GLASS else 0.75
        # before
        box(c, 0.3, y + 0.35, 3.7, y + 1.25, lower, k)
        box(c, 0.3, y + 1.25, 3.7, y + 2.15, WATER, 0.75)
        c.segment((0.3, y + 1.25), (3.7, y + 1.25), color=PULL if name else GREY, width=2.2 if name else 0.9, dash="solid" if name else "dashed")
        c.text((2.0, y + 0.78), STRUT + words)
        c.text((2.0, y + 1.7), STRUT + "water")
        if name:
            c.label((3.8, y + 1.25), name, pos="right", color=PULL)
        # apart
        c.arrow((4.75, y + 1.25), (5.9, y + 1.25), color=GREY, width=1.3)
        box(c, 6.5, y, 9.9, y + 0.9, lower, k)
        box(c, 6.5, y + 1.6, 9.9, y + 2.5, WATER, 0.75)
        c.segment((6.5, y + 0.9), (9.9, y + 0.9), color=PULL, width=2.2)
        c.segment((6.5, y + 1.6), (9.9, y + 1.6), color=PULL, width=2.2)
        c.text((8.2, y + 0.45), STRUT + words)
        c.text((8.2, y + 2.05), STRUT + "water")
        c.label((10.0, y + 1.6), r"\gamma", pos="right", color=PULL)
        c.label((10.0, y + 0.9), r"\gamma_\mathrm{sg}" if name else r"\gamma", pos="right", color=PULL)
        c.text((11.3, y + 1.45), STRUT + "the price:", pos="right")
        c.label((11.3, y + 0.95), r"W_\mathrm{a}" if name else r"2\gamma", pos="right")
    c.segment((0.3, 3.35), (13.1, 3.35), color=GREY, width=0.5)
