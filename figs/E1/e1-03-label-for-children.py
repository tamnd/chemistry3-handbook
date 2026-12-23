"""E1, Chapter 3, fig:tee-label. What the European rule asks for on a tube, and what stands there without it."""

from _e1 import page, tint
from _e1_03 import FLUORIDE, STRUT

from chb.figlib import FULL, figure

ASKED = (("Contains: Sodium Fluoride", "the name of the compound"), ("Children of 6 years and younger: ...", "a pea, an adult, a dentist's advice"),
         ("at most 0.15 \\% of fluoride", "a limit for the paste, not a line"))
FREE = (("1450 ppm F", "the number"), ("0.32 \\% sodium fluoride", "the share of the compound"))


@figure("e1-03-label-for-children", size=(FULL, 2.35), kind="drawing",
        alt="Two columns. The rule asks for the name of the fluoride compound, for a line about children of six years and younger when the paste has 0.1 to 0.15 percent, and it "
            "sets the limit of 0.15 percent. It does not ask for the number in ppm or for the percent of the compound.")
def label(c):
    page(c, FULL, 2.35)
    for x0, x1, head, rows, colour in ((0.2, 7.3, "the rule asks for", ASKED, FLUORIDE), (7.6, 13.25, "the maker adds it", FREE, "#6B7280")):
        c.rounded_rect(x0, 0.25, x1, 5.75, 0.12, color=colour, width=1.2, fill=tint(colour, 0.92))
        c.text(((x0 + x1) / 2, 5.35), STRUT + head)
        c.segment((x0, 5.0), (x1, 5.0), color=colour, width=0.8)
        for k, (a, b) in enumerate(rows):
            y = 4.25 - 1.5 * k
            c.text((x0 + 0.3, y + 0.2), STRUT + a, pos="right", gap=0)
            c.text((x0 + 0.3, y - 0.24), STRUT + b, pos="right", gap=0, color="mutedtext")
