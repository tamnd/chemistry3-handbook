"""P2, Chapter 5, fig:far-kiln. Limestone in a closed oven stops; under a chimney it goes to the end. A drawing, not a computation."""

from chb.figlib import BACK, WIDE, figure

STONE, LIME, HOT, GAS = "#94A3B8", "#F8FAFC", "#FBE3D0", "#475569"
PLACES = ((0.5, 0.45), (1.3, 0.45), (2.1, 0.45), (2.9, 0.45), (0.9, 1.1), (1.7, 1.1), (2.5, 1.1))


def block(c, x, y, fill):
    c.path([(x - 0.34, y - 0.28), (x + 0.34, y - 0.28), (x + 0.34, y + 0.28), (x - 0.34, y + 0.28)], closed=True, width=0.8, fill=fill)


@figure("p2-05-kiln", size=(WIDE, 2.4), kind="drawing",
        alt="Two hot ovens with seven blocks each. The left one is closed. Five blocks are grey limestone and two are white lime, and "
            "dots of carbon dioxide fill the room above. The right one has a chimney. The dots leave through it, and all seven "
            "blocks are white lime.")
def kiln(c):
    c.view(-0.6, 10.0, -1.0, 5.6)
    for x0, limes in ((0.0, 2), (6.0, 7)):
        c.path([(x0, 0), (x0 + 3.4, 0), (x0 + 3.4, 3.2), (x0, 3.2)], closed=True, color=None, fill=HOT, layer=BACK)
        for k, (x, y) in enumerate(PLACES):
            block(c, x0 + x, y, LIME if 7 - k <= limes else STONE)
    c.path([(0, 0), (3.4, 0), (3.4, 3.2), (0, 3.2)], closed=True, width=1.6)
    c.path([(7.2, 5.0), (7.2, 3.2), (6.0, 3.2), (6.0, 0), (9.4, 0), (9.4, 3.2), (8.2, 3.2), (8.2, 5.0)], width=1.6)
    for x, y in ((0.4, 1.8), (1.1, 2.7), (1.7, 2.0), (2.3, 2.8), (2.9, 2.1), (0.5, 2.6), (3.1, 2.7), (2.3, 1.85)):
        c.point((x, y), r=2.2, color=GAS)
    for x, y in ((7.1, 2.0), (7.6, 2.7), (8.1, 2.1), (7.5, 3.6), (7.9, 4.2)):
        c.point((x, y), r=2.2, color=GAS)
    c.arrow((7.7, 4.6), (7.7, 5.5), width=1.4)
    c.label((7.95, 5.2), r"\mathrm{CO_2}", pos="right", gap=8)
    c.text((1.7, 0), "closed: it stops", pos="below", gap=6)
    c.text((7.7, 0), "with a chimney: all becomes lime", pos="below", gap=6)
    c.label((5.0, 1.1), r"\mathrm{CaO}", pos="center", gap=0)
    c.label((4.2, 0.45), r"\mathrm{CaCO_3}", pos="center", gap=0)
    c.segment((5.4, 1.1), (6.5, 1.1), width=0.6, color="muted")
