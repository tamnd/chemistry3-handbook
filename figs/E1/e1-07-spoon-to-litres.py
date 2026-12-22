"""E1, Chapter 7, fig:bak-spoon-to-litres. A teaspoon of baking soda and its gas as cubes on one scale."""

from _e1_07 import MOLAR, N_SPOON, page

from chb.figlib import FILL, FULL, figure, tint

H = 2.9
GAS = N_SPOON * MOLAR
SIDE_GAS, SIDE_SPOON = (1000 * GAS) ** (1 / 3), 5 ** (1 / 3)          # cm
assert round(SIDE_GAS, 1) == 11.3 and round(SIDE_SPOON, 1) == 1.7 and round(1000 * GAS / 5, -1) == 290
K = 0.36                                                              # cm of the page for one cm of the kitchen


def cube(c, x, y, a, colour, k):
    """A cube with its lower left front corner at (x, y) and the edge a, seen a little from above and from the right."""
    d = 0.32 * a
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, color=colour, width=1.1, fill=tint(colour, k), layer=FILL)
    c.path([(x, y + a), (x + d, y + a + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, color=colour, width=1.1, fill=tint(colour, k + 0.05), layer=FILL)
    c.path([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, color=colour, width=1.1, fill=tint(colour, k - 0.08), layer=FILL)


@figure("e1-07-spoon-to-litres", size=(FULL, H), kind="drawing",
        alt="A small cube with the edge 1.7 cm for a teaspoon of baking soda, a large cube with the edge 11.3 cm for its 1.46 L of gas, and a carton of one litre beside "
            "them, all on one scale.")
def spoon_to_litres(c):
    page(c, FULL, H)
    c.segment((0.3, 1.2), (13.1, 1.2), color="muted", width=1.0)
    cube(c, 1.0, 1.2, K * SIDE_SPOON, "accent", 0.5)
    c.arrow((2.6, 2.4), (4.0, 2.4), color="muted", width=1.4)
    a = K * SIDE_GAS
    cube(c, 4.7, 1.2, a, "accent", 0.88)
    c.text((4.7 + a / 2, 1.2 + a / 2 + 0.3), "carbon dioxide", size="normalsize")
    c.text((4.7 + a / 2, 1.2 + a / 2 - 0.3), "1.46 L", size="normalsize")
    w, h = K * 7.0, K * 19.5                                          # a carton of 7 cm by 7.3 cm by 19.5 cm: one litre
    c.path([(10.6, 1.2), (10.6 + w, 1.2), (10.6 + w, 1.2 + 0.85 * h), (10.6 + w / 2, 1.2 + h), (10.6, 1.2 + 0.85 * h)], closed=True, color="muted", width=1.1, fill="white")
    c.segment((10.6, 1.2 + 0.85 * h), (10.6 + w, 1.2 + 0.85 * h), color="muted", width=0.8)
    c.text((10.6 + w / 2, 3.9), "milk")
    c.text((10.6 + w / 2, 3.35), "1 L")
    c.text((1.45, 0.7), "5 g of powder")
    c.text((1.45, 0.2), "in 5 mL")
    c.text((4.7 + a / 2, 0.55), "about 290 times the volume", color="mutedtext")
