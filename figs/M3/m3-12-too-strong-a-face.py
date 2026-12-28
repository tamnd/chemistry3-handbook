"""M3, Chapter 12, section 5. The price of a crack against the strength of the face, for threads of 1 mm."""

# names
from _crack import crack
from _m3 import curve, mark, page, plot, says, words
from _m3_12 import FIBRE, pull_out

from chb.figlib import BACK, FULL, figure, tint
# end

H = 3.2


@figure("m3-12-too-strong-a-face", size=(FULL, H), aspect="auto", kind="graph",
        alt="The price of a crack in kilojoules for each square metre against the shear stress that the face bears, from 0 to 100 megapascals. The line rises straight from zero to a sharp peak of 132 at 27 megapascals and then falls fast, to 37 at 50.7 and to 9 at 100. Left of the peak the threads slip out, right of it more and more of them break.")
def peak(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.55, 12.7, 7.1), (0, 100), (0, 150), (0, 20, 40, 60, 80, 100), (0, 50, 100, 150), "shear stress that the face bears, in MPa", r"price of the crack in kJ/m$^2$", grid=True)
    top = 3179 * 0.0168 / 2
    c.path([at(0, 0), at(top, 0), at(top, 150), at(0, 150)], closed=True, color=None, width=0, fill=tint(FIBRE, 0.86), layer=BACK)
    curve(c, at, pull_out, 0.001, top, colour=FIBRE, width=2.4, n=80)
    curve(c, at, pull_out, top, 100, colour=FIBRE, width=2.4, n=160)
    words(c, at(12, 0)[0], at(0, 137)[1], "all slip out")
    words(c, at(50, 0)[0], at(0, 137)[1], "more and more of them break")
    mark(c, *at(top, pull_out(top)))
    words(c, at(top, 0)[0] + 0.45, at(0, 122)[1], "peak at 27 MPa", pos="right", colour=FIBRE)
    v = 50.7
    mark(c, *at(v, pull_out(v)))
    words(c, at(v, 0)[0] + 0.2, at(0, pull_out(v))[1] + 0.3, "the measured face, 50.7 MPa", pos="right", colour="mutedtext")
    says(c, 13.35, 0.25, "computed with a model, threads of 1 mm, half of the volume")
