"""A1, Chapter 8, fig:rdx-look-here. The strip of the volume, and one electron with its two owners."""

from _a1 import strip
from _a1_08 import ANALYTE, STRUT, TITRANT, W, electron, page, tint

from chb.figlib import FULL, figure

H = 1.95


@figure("a1-08-look-here-first", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The strip of the seven verbs with measure in colour. Below it two circles A and B before the reaction, with an electron in A, and the same two "
            "circles after the reaction, with the electron in B.")
def look(c):
    page(c, FULL, H)
    strip(c, 0.2, W - 0.4, 4.45, lit=("measure",))
    for x, name, owner in ((3.1, "before", 0), (10.3, "after", 1)):
        for k, (ball, colour) in enumerate((("A", ANALYTE), ("B", TITRANT))):
            at = (x + (k - 0.5) * 2.3, 2.0)
            c.circle(at, 0.88, fill=tint(colour, 0.85), color=colour, width=1.1)
            c.text((at[0] - 0.35, at[1] + 0.3), STRUT + ball, color=colour)
            electron(c, at[0] + 0.22, at[1] - 0.2, 0.17, full=k == owner)
        c.text((x, 0.55), STRUT + name)
    c.arrow((5.55, 2.0), (7.85, 2.0), width=1.1)
    c.text((6.7, 2.4), STRUT + "one electron", color="mutedtext")
