"""F2, Chapter 6, fig:bat-soup-and-flask. A pot and a flask on two plates, cut open. The colours are a picture of an idea: no temperature was measured."""

from _f2_06 import BURNT, STEEL, heat, layered, plate, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them


def profile(z):
    """The share of the way from cold to hot at the height z, from 0 at the ground to 1 at the surface."""
    return 0.06 + 0.94 * max(0.0, 1 - z / 0.42) ** 1.6


@figure("f2-06-soup-and-flask", size=(FULL, 2.7), kind="drawing",
        alt="On the left a pot of soup stands on a cooker, cut open. The soup is blue, which means cold, from the surface down to more than half of its depth. "
            "Below that it turns yellow and then red, and a brown layer sticks to the metal. On the right a round flask stands on a hot plate. "
            "Its liquid has the same colours, with one small red spot at the lowest point, where the glass touches the plate.")
def soup_and_flask(c):
    c.view(-17, 17, -3.0, 14.6)
    for x in (-8.4, 8.4):
        plate(c, x, 0, w=14.0, h=2.7, glow=True)
    # the pot, 15 cm wide
    r, h, x = 6.2, 9.0, -8.4
    shape = [(r, 0.0), (r, h)]
    layered(c, [(0.0, 0.0), *shape], (x, 0.25), 7.2, lambda z: heat(profile(z)))
    c.path([(x - r, 0.25), (x + r, 0.25), (x + r, 0.7), (x + 0.5 * r, 0.55), (x, 0.8), (x - 0.4 * r, 0.6), (x - r, 0.75)], closed=True, color=None, fill=BURNT)
    c.path([(x - r - 0.3, 0.25 + h), (x - r, 0.25 + h), (x - r, 0.25), (x + r, 0.25), (x + r, 0.25 + h), (x + r + 0.3, 0.25 + h)], width=2.0, color=STEEL)
    for s in (-1, 1):
        c.path([(x + s * r, 8.2), (x + s * (r + 1.3), 8.2), (x + s * (r + 1.3), 7.0), (x + s * r, 7.0)], width=1.8, color=STEEL)
    # the flask, 500 mL
    x = 8.4
    piece = ch.glass.round_flask(c, (x, 0.0), 500, liquid=0, neck=4.0)
    high = ch.glass.level(piece.outline, 250)
    layered(c, piece.outline, (x, 0.0), high, lambda z: heat(profile(z)))
    for s in (-1, 1):
        c.path([(x + s * a, b) for a, b in piece.outline], width=0.9)
    c.text((-8.4, 12.6), "still cold")
    c.arrow((-8.4, 11.9), (-8.4, 6.2), width=0.8)
    c.text((-0.2, 5.0), "burnt", gap=0)
    c.arrow((-0.9, 4.3), (-8.4 + r - 0.7, 0.75), width=0.8)
    c.text((15.5, 4.2), "hottest", gap=0)
    c.arrow((14.6, 3.5), (9.0, 0.35), width=0.8)
