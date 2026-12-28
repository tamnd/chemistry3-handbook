"""T6, Chapter 4, section 5. The temperature along a tube with a cooled wall has a hill near the inlet."""

# names
from _t6 import FILL, MADE, REMOVED, mark, page, plot, says, tint, words
from _t6_04 import cooled, same

from chb.figlib import FULL, figure
# end

H = 3.2


@figure("t6-04-cooled-tube-profile", size=(FULL, H), kind="graph",
        alt="The temperature along a tube whose wall is held at 350 kelvin. The liquid comes in at 350, climbs to 360.6 kelvin after about a quarter of the way, and falls slowly back to 352 at the end. A dashed line shows the wall. The shaded space between them drives the heat out.")
def way(c):
    page(c, FULL, H)
    way_ = cooled(1.0, 14.0)
    top = max(way_, key=lambda p: p[1])
    same(top[1], 360.6, 1)
    same(way_[-1][1], 351.9, 1)
    at = plot(c, (1.7, 1.4, 9.7, 6.7), (0, 1), (348, 363), (0, 0.25, 0.5, 0.75, 1), (350, 355, 360), "way through the tube", "temperature, K", grid=True)
    pts = [at(s, t) for s, t, _ in way_[::20]]
    c.path([*pts, at(1, 350), at(0, 350)], closed=True, color=None, width=0, fill=tint(REMOVED, 0.86), layer=FILL)
    c.path([at(0, 350), at(1, 350)], color=REMOVED, width=1.6, dash="dashed")
    c.path(pts, color=MADE, width=2.6)
    mark(c, *at(top[0], top[1]), "ink", r=0.1)
    for s in (0.08, 0.24, 0.45, 0.7):
        t = way_[round(s * 2000)][1]
        c.arrow(at(s, t - 0.2), at(s, 350.1), color=REMOVED, width=0.8 + 0.18 * (t - 350))
    words(c, *at(0.29, 361.4), "the hill: 10.6 K", pos="right", colour=MADE)
    words(c, *at(0.60, 349), "cooled wall", colour=REMOVED)
    words(c, 10.1, 5.8, ["Without cooling this", "liquid gets 100 K", "warmer."], pos="right", colour=MADE)
    words(c, 10.1, 3.6, ["The width between the", "lines drives the heat", "through the wall."], pos="right", colour=REMOVED)
    says(c, 13.35, 0.4, "computed, invented reaction")
