"""F4, Chapter 6, fig:dep-ala-cross. L-alanine from the drawing with wedges to the cross, by turning the model."""

from _f4_06 import cross, hand, page

from chb.figlib import FULL, figure


@figure("f4-06-alanine-as-cross", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="L-alanine, C3H7NO2, three times. First with COOH and CH3 on plain lines, NH2 on a full wedge and H on a broken one. "
            "Then turned so that COOH is above and CH3 below, both away from the reader. Then as a cross with NH2 at the left.")
def alanine_as_cross(c):
    page(c, FULL, 1.75, low=0.0)
    y = 2.6
    hand(c, (2.1, y - 0.1), {"COOH": (210, "-"), "CH3": (-30, "-"), "NH2": (65, "w"), "H": (115, "h")}, want="L", size=1.05)
    hand(c, (6.75, y), {"COOH": (90, "h"), "CH3": (-90, "h"), "NH2": (180, "w"), "H": (0, "w")}, want="L", size=1.05)
    cross(c, (11.3, y), [("NH2", "H")], "COOH", "CH3", arm=1.0, end=1.05)
    for x in (4.2, 9.0):
        c.arrow((x - 0.3, y), (x + 0.4, y), color="muted")
    for x, words in ((2.1, "with wedges"), (6.75, "COOH up, ends away"), (11.3, "as a cross")):
        c.text((x, 0.4), words, color="mutedtext")
