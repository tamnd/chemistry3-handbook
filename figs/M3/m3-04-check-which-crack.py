"""M3, Chapter 4, section 5. Three plates of one alloy, for a check question."""

# names
import math

from _m3 import CRACK, METAL, curve, dot, page, plot, root, says, words

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("m3-04-check-which-crack", size=(FULL, H), aspect="auto", kind="graph",
        alt="The half length of the largest crack that stays against the stress, for an aluminium alloy with 24 megapascal root metre. The curve falls from 24 millimetres at 87 megapascals over 8 at 150 to 3 at 250 megapascals. Three points: A at 100 megapascals and 10 millimetres, B at 200 megapascals and 8 millimetres, C at 250 megapascals and 2 millimetres.")
def which(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 12.7, 6.4), (0, 300), (0, 25), (0, 50, 100, 150, 200, 250, 300), (0, 5, 10, 15, 20, 25), "stress in MPa", "half length of the crack in mm", grid=True)

    def a(s):
        return (24 / s) ** 2 / math.pi * 1e3

    curve(c, at, a, root(lambda s: a(s) - 25, 50, 200), 274, colour=METAL, width=2.2)
    words(c, *at(112, 19), "the largest crack that stays", pos="right", colour=METAL)
    for name, s, v in (("A", 100, 10), ("B", 200, 8), ("C", 250, 2)):
        x, y = at(s, v)
        dot(c, x, y, colour=CRACK, r=0.12)
        words(c, x - 0.3, y, rf"\textbf{{{name}}}", colour=CRACK)
    says(c, 13.35, 0.2, r"computed, with 24 MPa\,m$^{1/2}$; the three plates are invented")
