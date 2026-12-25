"""B2, Chapter 12: how the CO2 is set on the five."""

from _b2_12 import ELECTRON, LABEL, OXYGEN, arrow, bow, lines, oxo, page, stem, words

from chb.figlib import FULL, figure

H = 2.8
P = "OPO₃²⁻"


@figure("b2-12-rubisco-adds-co2", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three steps in columns. First ribulose 1,5-bisphosphate with C=O at C2. Then its form with a double bond between C2 and C3 and two OH; a curved arrow goes from the double "
            "bond to the carbon atom of CO2. Then a chain with a new COO- group at C2, marked with a ring. Water cuts it between C2 and C3 into two pieces with three carbon atoms.")
def adds(c):
    page(c, FULL, H)
    top, hi = 5.9, 0.78
    # the five
    x = 1.0
    stem(c, x, top, (("", "H₂" + P), ("", ""), ("H", "OH"), ("H", "OH"), ("", "H₂" + P)), (1, 1, 1, 1), hi)
    oxo(c, x, top - hi)
    # with a double bond
    x = 4.65
    stem(c, x, top, (("", "H₂" + P), ("HO", ""), ("", "OH"), ("H", "OH"), ("", "H₂" + P)), (1, 2, 1, 1), hi)
    gx, gy = 6.55, top - 1.5 * hi + 0.35
    words(c, gx, gy, "C", LABEL)
    c.circle((gx, gy), 0.23, color=LABEL, width=1.4)
    for s in (-1, 1):
        words(c, gx, gy + 0.62 * s, "O", OXYGEN)
        for d in (-0.045, 0.045):
            c.segment((gx + d, gy + 0.24 * s), (gx + d, gy + 0.44 * s), color="ink", width=1.0)
    bow(c, (x + 0.12, top - 1.5 * hi), (gx - 0.28, gy - 0.08), -0.25, ELECTRON, 1.5)
    bow(c, (gx + 0.1, gy + 0.32), (gx + 0.2, gy + 0.68), -0.25, ELECTRON, 1.3)
    # the six
    x = 9.0
    stem(c, x, top, (("", "H₂" + P), ("HO", ""), ("", ""), ("H", "OH"), ("", "H₂" + P)), (1, 1, 1, 1), hi)
    # two threes
    words(c, 9.62, top - hi, "C", LABEL)
    c.circle((9.62, top - hi), 0.23, color=LABEL, width=1.4)
    words(c, 9.86, top - hi, "OO⁻", pos="right")
    c.segment((9.15, top - hi), (9.39, top - hi), color="ink", width=1.0)
    c.segment((8.2, top - 1.5 * hi), (10.6, top - 1.5 * hi), color=OXYGEN, width=1.4, dash="dashed")
    words(c, 10.65, top - 1.5 * hi, "H₂O", OXYGEN, "right")
    y = 0.95
    oxo(c, x, top - 2 * hi)
    for a, b, k in ((2.2, 3.85, 2.5), (6.2, 8.2, 3.5)):
        arrow(c, (a, top - k * hi), (b, top - k * hi), "mutedtext", 1.3)
    lines(c, 1.6, 6.65, ["the five"], "mutedtext")
    lines(c, 5.3, 6.65, ["ready to give electrons"], "mutedtext")
    lines(c, 9.8, 6.65, ["a six, for a moment"], "mutedtext")
    words(c, 0.4, y, "two threes:", "mutedtext", "right")
    words(c, 3.0, y, "⁻OO", pos="left")
    words(c, 3.27, y, "C", LABEL)
    c.circle((3.27, y), 0.23, color=LABEL, width=1.4)
    c.segment((3.5, y), (3.74, y), color="ink", width=1.0)
    words(c, 3.77, y, "CH(OH)", pos="right")
    c.segment((4.95, y), (5.17, y), color="ink", width=1.0)
    words(c, 5.19, y, "CH₂" + P, pos="right")
    words(c, 7.2, y, "and the same one without a ring", "mutedtext", "right")
