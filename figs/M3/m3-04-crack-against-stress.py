"""M3, Chapter 4, section 5. The largest crack that stays, against the stress, for glass, an aluminium alloy and a steel."""

# names
import math

from _m3 import CERAMIC, METAL, dot, page, powers, says, words
from _m3_04 import TINTS

from chb.figlib import FULL, figure
# end

H = 3.5
ROWS = (("window glass", 0.75, 41, CERAMIC, 7, "breaks at 41 MPa"), ("aluminium", 24, 274, METAL, 30, "yields at 274 MPa"), ("steel", 50, 390, TINTS["steel-4130"], 62, "yields at 390 MPa"))


@figure("m3-04-crack-against-stress", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three parallel falling lines on axes with powers of ten: the half length of the largest crack that stays, against the stress. Glass: 9 millimetres at 4.5 megapascals and 0.11 millimetres at 41 megapascals. Aluminium: 18 millimetres at 100 megapascals and 2.4 millimetres at 274, where it yields. Steel: 80 millimetres at 100 megapascals and 5.2 millimetres at 390, where it yields.")
def allowed(c):
    page(c, FULL, H)
    at = powers(c, (1.9, 1.5, 12.6, 7.5), (1, 1000), (0.01, 1000), ((0, "1"), (1, "10"), (2, "100"), (3, "1,000")),
                ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1,000")), "stress in MPa", "half length of the largest crack that stays, in mm")

    def a(k, s):
        return (k / s) ** 2 / math.pi * 1e3

    for name, k, end, colour, where, note in ROWS:
        first = max(1, k / math.sqrt(math.pi))
        c.segment(at(first, a(k, first)), at(end, a(k, end)), color=colour, width=2.4)
        x, y = at(end, a(k, end))
        dot(c, x, y, colour=colour, r=0.1)
        u, v = at(where, a(k, where))
        if name == "aluminium":
            words(c, u - 0.12, v - 0.2, rf"\textbf{{{name}}}", pos="left", colour=colour)
        else:
            words(c, u + 0.12, v + 0.25, rf"\textbf{{{name}}}", pos="right", colour=colour)
    words(c, *at(39, 0.035), ["common panes", "break at 41 MPa"], colour=CERAMIC, line=0.38)
    words(c, *at(300, 1.0), ["these bars yield", "at 274 and 390 MPa"], colour=METAL, line=0.38)
    words(c, *at(4.6, 0.035), ["a crack below its line stays,", "a crack above it runs"], colour="mutedtext", line=0.42)
    says(c, 13.35, 0.22, r"computed, with 0.75, 24 and 50 MPa\,m$^{1/2}$")
