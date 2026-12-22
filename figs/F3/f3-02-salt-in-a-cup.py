"""F3, Chapter 2, fig:usi-salt-in-a-cup. A cup of 250 mL beside 2.25 g and 2250 g of solid salt, all on one scale."""

from _f3_02 import GOOD, POINT, oval, pi, tint

from chb.figlib import WIDE, figure

HALITE = 2.16                                            # g/cm3
SMALL, LARGE = (2.25 / HALITE) ** (1 / 3), (2250 / HALITE) ** (1 / 3)                    # cm
RADIUS, HEIGHT = 3.4, 250 / (pi * 3.4 ** 2)              # cm, the water in the cup
assert f"{SMALL:.2f} {LARGE:.1f} {HEIGHT:.2f} {250 * 0.154 * 58.44 / 1000:.2f}" == "1.01 10.1 6.88 2.25"


def cube(c, x, a, colour):
    """A cube with the edge a that stands at (x, 0), seen a little from the right and from above."""
    d = 0.32 * a
    c.polygon([(x, 0), (x + a, 0), (x + a, a), (x, a)], color=colour, width=0.9, fill=tint(colour, 0.8))
    c.polygon([(x, a), (x + a, a), (x + a + d, a + d), (x + d, a + d)], color=colour, width=0.9, fill=tint(colour, 0.92))
    c.polygon([(x + a, 0), (x + a + d, d), (x + a + d, a + d), (x + a, a)], color=colour, width=0.9, fill=tint(colour, 0.65))


@figure("f3-02-salt-in-a-cup", size=(WIDE, 2.4), kind="drawing",
        alt="A cup with 250 millilitres of water, 7 centimetres wide. At its left a cube of salt with an edge of 1 centimetre, 2.25 grams. At its right a "
            "cube of salt with an edge of 10 centimetres, 2250 grams, which is wider and higher than the cup.")
def salt_in_a_cup(c):
    c.segment((-7.5, 0), (24.5, 0), color="muted", width=0.8)
    cube(c, -5.2, SMALL, GOOD)
    c.text((-4.5, 2.9), "2.25 g", pos="center", color=GOOD)
    r, b = RADIUS, 0.8                                   # b: the small half axis of the rims
    c.polygon(oval(4, 0.9, r, b, 20, 40) + oval(4, HEIGHT + 0.9, r, b, 0, 20), color=None, fill=tint(GOOD, 0.8))
    c.polygon(oval(4, HEIGHT + 0.9, r, b), color=GOOD, width=0.8, fill=tint(GOOD, 0.92))
    c.curve(oval(4, 9.6, r, b), color="ink", width=1.1)
    c.path([(4 - r, 9.6), (4 - r, 0.9)] + oval(4, 0.9, r, b, 20, 40) + [(4 + r, 9.6)], width=1.1)
    c.curve([(4 + r, 8.0), (4 + r + 2.0, 7.6), (4 + r + 2.2, 4.8), (4 + r + 1.6, 3.2), (4 + r, 2.6)], color="ink", width=1.1)
    c.text((4, 4.2), "250 mL", pos="center")
    cube(c, 11.6, LARGE, POINT)
    c.text((11.6 + LARGE / 2, LARGE / 2), "2250 g", pos="center", color=POINT)
    c.segment((-5.2, -1.0), (4.8, -1.0), width=0.9)
    for x in (-5.2, 4.8):
        c.segment((x, -1.25), (x, -0.75), width=0.9)
    c.text((5.2, -1.0), "10 cm", pos="right", gap=0, size="footnotesize")
