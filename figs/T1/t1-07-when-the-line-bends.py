"""T1, Chapter 7, Section 2. Table 28 of Zawidzki 1900: carbon disulfide and acetone, liquid and vapour."""

from _t1 import page, words
from _t1_07 import GREY, LIQ, VAP, measured, plot, ring

from chb.figlib import FULL, figure

H = 3.3
ROWS = measured("table-28.csv")
PA, PB = ROWS[-1][2], ROWS[0][2]
assert (PA, PB) == (512.3, 343.8)
_far = max(ROWS, key=lambda r: r[2] / (r[0] * PA + (1 - r[0]) * PB))
assert (round(_far[2]), round(_far[0] * PA + (1 - _far[0]) * PB)) == (622, 403)


@figure("t1-07-when-the-line-bends", size=(FULL, H), kind="graph",
        alt="Pressure in mmHg against the share of carbon disulfide, at 35.17 degrees Celsius. A dashed straight line goes from 343.8 to 512.3. The measured points of the liquid climb far above it to a top of 655 at a share of two thirds and come down again. The measured points of the vapour lie below those of the liquid on both sides and touch them at the top, where a ring stands.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 11.6, 7.2), (0, 1), (300, 700), (0, 0.2, 0.4, 0.6, 0.8, 1), (300, 400, 500, 600, 700), "Share of carbon disulfide", "Pressure, mmHg", grid=True, tick=lambda v: f"{v:g}")
    c.path([at(0, PB), at(1, PA)], color=GREY, width=1.4, dash="dashed")
    c.path([at(x, p) for x, _, p in sorted(ROWS)], color=LIQ, width=1.2)
    for x, y, p in ROWS:
        c.circle(at(x, p), 0.065, color=LIQ, fill=LIQ, width=0.6)
        if y:
            c.circle(at(y, p), 0.065, color=VAP, fill="white", width=0.9)
    c.circle(at(0.67, 655), 0.24, color="ink", width=1.5)
    words(c, at(0.15, 0)[0], at(0, 640)[1], ["liquid", "(full circles)"], colour=LIQ)
    words(c, at(0.56, 0)[0], at(0, 535)[1], ["vapour", "(open circles)"], colour=VAP)
    words(c, at(0.75, 0)[0], at(0, 440)[1], "the straight line", colour=GREY)
    words(c, at(0.67, 0)[0], at(0, 685)[1], "one mixture for both")
