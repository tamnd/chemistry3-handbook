"""O1, Chapter 14, fig:map-error-likeness. Alike to the eye and two ways; unlike to the eye and one step."""

from _o1_14 import RIGHT, WRONG, cross, hook, mol, page, plus, ring, way, words

from chb.figlib import FULL, figure

H = 3.3


@figure("o1-14-error-by-likeness", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four rows. The first two begin with bromides that look alike, each with ethoxide: 1-bromo-3-methylbutane gives the "
            "ether, and 1-bromo-2,2-dimethylpropane gives next to nothing. The last two look different: an ion with bromine at "
            "the other end closes to a ring of five, and cyanide with 1-bromobutane gives pentanenitrile. In both a pair comes "
            "from behind and bromide goes.")
def likeness(c):
    page(c, FULL, H)
    words(c, 0.2, 8.0, "look alike", "accent", "right")
    words(c, 0.2, 3.75, "do the same", "accent", "right")
    for y, name in ((7.05, "1-bromo-3-methylbutane"), (5.2, "1-bromo-2-2-dimethylpropane")):
        mol(c, name, 0.6, y, 0.85)
        plus(c, 4.35, y)
        mol(c, "ethoxide", 4.8, y, 0.85)
        way(c, 7.4, y, 0.9)
        if y > 6:
            mol(c, "1-ethoxy-3-methylbutane", 8.7, y, 0.76)
            hook(c, 13.05, y)
        else:
            words(c, 8.7, y, "next to nothing", WRONG, "right")
            cross(c, 13.05, y)
    c.segment((0.2, 4.2), (13.2, 4.2), color="light", width=0.8)
    mol(c, "4-bromobutan-1-olate", 0.6, 2.75, 0.85)
    way(c, 7.4, 2.75, 0.9)
    mol(c, "oxolane", 8.7, 2.75, 0.85)
    mol(c, "1-bromobutane", 0.6, 0.85, 0.85)
    plus(c, 4.35, 0.85)
    mol(c, "cyanide", 4.8, 0.85, 0.85)
    way(c, 7.4, 0.85, 0.9)
    mol(c, "pentanenitrile", 8.7, 0.85, 0.8)
    for y in (2.75, 0.85):
        hook(c, 13.05, y, colour=RIGHT)
