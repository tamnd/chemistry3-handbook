"""T6, Chapter 7, section 2. E(t) with the part that has left after three minutes, and F(t) with the same number as a height."""

from _t6 import REAL, TANK, page, plot, ring, says, tint, words
from _t6_07 import BACK, E_PULSE, FILL, F_PULSE, FULL, TIME, figure, same

H = 3.05
CUT = 3
same(F_PULSE[CUT], 0.5, 9)


@figure("t6-07-e-and-f", size=(FULL, H), kind="graph",
        alt="Two graphs of the invented pulse. Left: E of t with the area up to three minutes shaded; it is 0.50. Right: F of t, which climbs from 0 to 1 and has the height 0.50 at three minutes. The area above F, up to the line at one, has pale stripes and the words: this area is the mean time.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.4, 5.9, 6.0), (0, 9.4), (0, 0.275), (0, 3, 6, 9), (0, 0.1, 0.2), "minutes", r"$E(t)$ in $\mathrm{min^{-1}}$")
    pts = [at(t, y) for t, y in zip(TIME, E_PULSE, strict=True)]
    c.path([*pts[:CUT + 1], at(CUT, 0)], closed=True, color=None, width=0, fill=tint(TANK, 0.55), layer=FILL)
    c.path(pts, color=REAL, width=1.8)
    for p in pts:
        ring(c, *p)
    words(c, *at(1.85, 0.055), "0.50")
    words(c, at(4.6, 0)[0], at(0, 0.215)[1], ["gone after", "3 minutes"], pos="right", colour=TANK)
    c.segment((at(4.5, 0)[0], at(0, 0.205)[1]), at(2.6, 0.13), color=TANK, width=0.9)
    at = plot(c, (8.0, 1.4, 12.7, 6.0), (0, 9.4), (0, 1.1), (0, 3, 6, 9), (0, 0.5, 1), "minutes", "$F(t)$")
    pts = [at(t, y) for t, y in zip(TIME, F_PULSE, strict=True)]
    c.path([*pts, at(0, 1)], closed=True, color=None, width=0, fill=tint("#B7791F", 0.8), layer=BACK)
    c.segment(at(0, 1), at(9.4, 1), width=0.8, dash="dotted")
    c.path(pts, color=REAL, width=1.8)
    for p in pts:
        ring(c, *p)
    c.path([at(CUT, 0), at(CUT, 0.5), at(0, 0.5)], color=TANK, width=1.4, dash="dashed")
    words(c, *at(2.0, 0.86), ["this area", "is the mean"])
    says(c, 13.3, 0.3, "invented")
