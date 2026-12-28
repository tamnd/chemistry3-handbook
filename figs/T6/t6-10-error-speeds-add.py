"""T6, Chapter 10, section 8. The wrong sum of speeds and the true curve."""

# names
from _t6 import RIGHT, WRONG, curve, page, plot, says, words

from chb.figlib import FULL, figure
# end

H = 3.1


@figure("t6-10-error-speeds-add", size=(FULL, H), kind="graph",
        alt="Rate constants against the coefficient of the film from 0 to 0.06 metre in a second, for a surface of 0.02. The dashed red line of the wrong sum starts at 0.02 when the film is closed. The solid green curve of the resistances starts at zero and climbs slowly.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 12.0, 6.8), (0, 0.06), (0, 0.085), (0, 0.02, 0.04, 0.06), (0, 0.02, 0.04, 0.06, 0.08), "film: transfer coefficient, m/s", "the whole, m/s", tick=lambda v: f"{v:.2f}", ytick=lambda v: f"{v:.2f}")
    c.segment(at(0, 0.02), at(0.06, 0.08), color=WRONG, width=2.0, dash="dashed")
    curve(c, at, lambda x: 0 if x == 0 else 1 / (1 / x + 50), 0, 0.06, colour=RIGHT, width=2.6, n=200)
    words(c, *at(0.029, 0.058), "speeds added: wrong", pos="left", colour=WRONG)
    words(c, *at(0.036, 0.0075), "resistances added", pos="right", colour=RIGHT)
    c.circle(at(0, 0.02), 0.13, color=WRONG, width=1.6)
    words(c, *at(0.0014, 0.0475), ["closed film,", "and still 0.02?"], pos="right")
    says(c, 13.35, 0.35, "computed")
