"""M3, Chapter 12, section 8. The mean, the two limits and three measured values."""

# names
from _m3 import COMPOSITE, WRONG, curve, dot, page, plot, says, words
from _m3_12 import CARBON, limits

from chb.figlib import FULL, figure
# end

H = 3.2


@figure("m3-12-error-average", size=(FULL, H), aspect="auto", kind="graph",
        alt="The modulus against the share of the volume, for threads of 223 gigapascals in a resin of 3. The upper limit is a straight line, and it is the mean. The lower limit stays near the bottom up to a share of 0.8 and then climbs steeply. A dot at 0.60 and 135 lies on the upper line. A dot at 0.60 and 10 lies next to the lower line. A dot at 0.50 and 70 lies between them.")
def mean(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.55, 9.6, 7.1), (0, 1), (0, 250), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 50, 100, 150, 200, 250), "share of the threads in the volume", "modulus in GPa", grid=True)
    curve(c, at, lambda v: limits(v, 223)[0], 0, 1, colour=WRONG, width=2.2, n=2)
    curve(c, at, lambda v: limits(v, 223)[1], 0, 1, colour=COMPOSITE, width=2.2, n=200)
    for v, e, t in ((0.6, 135, "pulled along the threads"), (0.5, 70, "a cloth"), (0.6, 10, "pulled across them")):
        dot(c, *at(v, e), colour=CARBON, r=0.12)
        y = at(0, {135: 135, 70: 70, 10: 37}[e])[1]
        words(c, 10.0, y, t, pos="right")
        c.segment((at(v, e)[0] + 0.18, at(v, e)[1]), (9.9, y), color="mutedtext", width=0.8, dash="dashed")
    words(c, at(0.68, 0)[0], at(0, 212)[1], "the mean", pos="left", colour=WRONG)
    words(c, at(0.3, 0)[0], at(0, 26)[1], "the lower limit", colour=COMPOSITE)
    says(c, 13.35, 0.25, "measured values; both lines are computed")
