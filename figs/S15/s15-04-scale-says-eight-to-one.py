"""S15, Chapter 4, fig:kar-scale-says-eight-to-one. Nine grams of water are one gram of hydrogen and eight grams of oxygen."""

from _s15 import STRUT, page, pocket_scale
from _s15_04 import HYDROGEN, OXYGEN, bottle, glass

from chb.figlib import FULL, figure

PARTS = (9 * 2.016 / 18.016, 9 * 16.00 / 18.016)
assert [round(p) for p in PARTS] == [1, 8]


@figure("s15-04-scale-says-eight-to-one", size=(0.95 * FULL, 1.75), kind="drawing",
        alt="Three scales in a row. A glass with water: 9 g. Then an arrow, a bottle of hydrogen: 1 g, a plus sign and a bottle of oxygen: 8 g. The glass and the bottles are not counted in the masses.")
def scales(c):
    page(c, 0.95 * FULL, 1.75)
    for x, t in ((2.0, "9 g"), (6.7, "1 g"), (10.8, "8 g")):
        pocket_scale(c, x, 0.85, t)
    glass(c, 2.0, 1.63, 1.2, 1.7, 0.6)
    bottle(c, 6.7, 1.63, 1.4, 2.0, colour=HYDROGEN)
    bottle(c, 10.8, 1.63, 1.4, 2.0, colour=OXYGEN)
    for x, t in ((2.0, "water"), (6.7, "hydrogen"), (10.8, "oxygen")):
        c.text((x, 0.4), STRUT + t)
    c.arrow((3.7, 2.2), (5.0, 2.2), width=1.3)
    c.text((8.75, 2.2), "+", size="Large")
