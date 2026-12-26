"""O2, Chapter 13, fig:sug-check-share. The ruler for mannose from -17.0 to +29.3, with the end of the dial at +14.2."""

from _o2_13 import page, ruler, say

from chb.figlib import FULL, figure

H = 1.45


@figure("o2-13-check-share-of-another", size=(FULL, H), aspect="auto", kind="graph",
        alt="A ruler. Its left end is pure β-mannose at -17.0 and its right end is pure α-mannose at +29.3. A green mark stands at +14.2, nearer to the right end. A thicker line shows the zero.")
def share(c):
    page(c, FULL, H)
    at = ruler(c, 1.5, 11.9, 1.75, -17.0, 29.3, 14.2, "")
    c.segment((at(0), 1.75), (at(0), 2.25), color="ink", width=1.6)
    say(c, at(0), 1.42, "0")
    say(c, (at(-17.0) + at(14.2)) / 2, 0.55, "?")
    say(c, (at(14.2) + at(29.3)) / 2, 0.55, "?")
