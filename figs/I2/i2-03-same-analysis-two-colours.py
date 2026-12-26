"""I2, Chapter 3, fig:cis-two-colours. The green and the violet solution, the ion in each, and the one formula."""

from _i2_03 import GREEN, VIOLET, f, green, page, panel, tint, violet

from chb.figlib import FULL, figure

COLOURS = "real"


def beaker(c, x, y, colour):
    c.polygon([(x - 0.95, y), (x + 0.95, y), (x + 0.95, y + 1.35), (x - 0.95, y + 1.35)], fill=tint(colour, 0.35), color=None, width=0)
    c.path([(x - 1.05, y + 2.1), (x - 0.95, y + 2.0), (x - 0.95, y), (x + 0.95, y), (x + 0.95, y + 2.0), (x + 1.05, y + 2.1)], color="#475569",
           width=1.4)


@figure("i2-03-same-analysis-two-colours", size=(FULL, 3.2), aspect="auto", kind="three-views",
        alt="Two rows. Above a green solution and an ion with one chloride above and one below the cobalt. Below a violet solution and an ion with "
            "two chlorides side by side. In both ions two arcs join four nitrogen atoms in pairs. On the right the same formula stands twice.")
def same_analysis_two_colours(c):
    page(c, FULL, 3.2)
    for k, (colour, word, draw, how) in enumerate(((GREEN, "green", green, "across from each other"), (VIOLET, "violet", violet, "neighbours"))):
        y = 4.2 - 4.05 * k
        panel(c, 0.1, y, 13.36, y + 3.85)
        beaker(c, 1.65, y + 1.0, colour)
        c.text((1.65, y + 0.5), r"\strut " + word, gap=0)
        draw(c, 5.6, y + 1.92, s=1.2)
        c.label((10.4, y + 2.75), f("[CoCl2(en)2]Cl"), pos="center", gap=0)
        c.text((10.4, y + 1.75), r"\strut the two chlorides are", gap=0, color="mutedtext")
        c.text((10.4, y + 1.2), r"\strut " + how, gap=0)
