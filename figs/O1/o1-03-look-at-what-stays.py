"""O1, Chapter 3, fig:whe-what-stays. Ethanoic acid gives a proton away, and the ion is the thing to look at."""

from _o1_03 import RIGHT, molecules, page, paint, put, tint, way, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

COLOURS = "real"
ACID, ION = molecules.structure("structures/acetic-acid.yaml"), molecules.structure("structures/ethanoate.yaml")


@figure("o1-03-look-at-what-stays", size=(FULL, 1.9), kind="structure",
        alt="On the left the Lewis structure of ethanoic acid. An arrow leads to two things: a small grey H+ with the words the same for every acid, and the "
            "ethanoate ion in a large pale field with red spots at its two oxygen atoms and the words different for every acid.")
def stays(c):
    page(c, FULL, 1.9)
    c.polygon([(7.9, 0.95), (13.0, 0.95), (13.0, 4.65), (7.9, 4.65)], fill=tint(RIGHT, 0.9), color=None, layer=FILL)
    d = put(c, lambda cc, p: molecules.lewis(cc, ACID, p), 0.3, 2.75)
    way(c, d.box[2] + 0.35, 2.75, 0.9)
    words(c, 6.15, 2.75, r"$\mathrm{H^+}$", "mutedtext")
    words(c, 7.2, 2.75, "+")
    e = put(c, lambda cc, p: molecules.lewis(cc, ION, p), 8.5, 2.8)
    paint(c, e, {k: -0.6 for k in range(1, 5) if ION.atoms[k - 1].symbol == "O"}, signs=False)
    words(c, 6.15, 0.45, "the same each time", "mutedtext")
    words(c, 10.45, 0.45, "look here", RIGHT)
