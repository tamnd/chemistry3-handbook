"""M3, Chapter 4, section 5. A rod and a thread of glass, and the largest crack that fits their strength."""

# names
import math

from _crack import crack
from _m3 import CERAMIC, CRACK, LINE, page, says, words

from chb.figlib import FULL, MARK, figure, tint
# end

H = 2.9


@figure("m3-04-thin-means-short-cracks", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two pairs of pictures. Left the cross section of the rod, 1.02 millimetres thick, and a lens on its edge that shows a crack 6 micrometres deep. Right the cross section of the thinnest thread, 3.3 micrometres thick, and a lens on its edge that shows a crack 16 nanometres deep, about 60 atoms. In both the crack is about half a percent of the thickness.")
def thin_glass(c):
    page(c, FULL, H)
    s = 2.54 * FULL / 2
    for k, (name, wide, deep, strength) in enumerate((("the rod", "1.02 mm", "6 µm", "172 MPa"), ("the thinnest thread", "3.3 µm", "16 nm, about 60 atoms", "3,385 MPa"))):
        x = s * k + 1.75
        c.circle((x, 3.9), 1.3, fill=tint(CERAMIC, 0.85), color=CERAMIC, width=1.3)
        c.path([(x - 1.3, 2.35), (x + 1.3, 2.35)], arrow="<->", width=1.0)
        words(c, x, 2.0, wide)
        c.circle((x + 1.3, 3.9), 0.14, fill=None, color=LINE, width=1.1, layer=MARK)
        X, Y, R = s * k + 5.1, 4.0, 1.35
        c.segment((x + 1.33, 4.04), (X - 0.75, Y + 1.12), color=LINE, width=0.8)
        c.segment((x + 1.33, 3.76), (X - 0.75, Y - 1.12), color=LINE, width=0.8)
        arc = [(X + R * math.cos(t / 20 * math.pi / 2 * 2 + math.pi / 2), Y + R * math.sin(t / 20 * math.pi / 2 * 2 + math.pi / 2)) for t in range(21)]
        c.path([(X, Y + 0.13), (X, Y + R), *arc[1:-1], (X, Y - R), (X, Y - 0.13), (X - 1.0, Y)], closed=True, color=CERAMIC, width=1.2, fill=tint(CERAMIC, 0.85))
        c.path([(X, Y + 0.13), (X - 1.0, Y), (X, Y - 0.13)], color=CRACK, width=2.0)
        c.circle((X, Y), R, fill=None, color=LINE, width=1.3, layer=MARK)
        c.path([(X - 1.0, Y - 0.4), (X, Y - 0.4)], arrow="<->", width=0.9, color=CRACK)
        words(c, X, 2.3, deep, colour=CRACK)
        words(c, s * (k + 0.5), 6.7, rf"\textbf{{{name}}}, {strength}")
    c.segment((s, 1.2), (s, 6.9), color="light", width=0.8)
    words(c, s, 1.15, r"in both of them the crack is about half a percent of the thickness", colour="mutedtext")
    says(c, 13.35, 0.3, r"computed from the strengths of 1921, with 0.75 MPa\,m$^{1/2}$")
