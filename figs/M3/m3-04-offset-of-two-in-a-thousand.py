"""M3, Chapter 4, section 2. How the yield strength is read from the first percent."""

# names
from _m3 import CRACK, PULL, arrow, dot, line, page, plot, says, words
from _m3_04 import TINTS, bars, kind, numbers, thin

from chb.figlib import FULL, MARK, figure
# end

H = 3.2


@figure("m3-04-offset-of-two-in-a-thousand", size=(FULL, H), aspect="auto", kind="graph",
        alt="The first 0.8 percent of strain of the second bar of steel 4130. The points follow a straight line up to about 300 megapascals and then bend to the right. A second line, parallel to the first and 0.2 percent further right, cuts the curve at 0.45 percent and 364 megapascals. This point is marked as the yield strength.")
def offset(c):
    page(c, FULL, H)
    p = bars()["steel-4130-2"]
    n = numbers("steel-4130-2")
    slope = 10 * n["modulus"]                            # MPa for one percent
    low = [q for q in p if 0.15 * n["strength"] < q[1] < 0.45 * n["strength"] and q[0] < 0.01]
    zero = sum(100 * e - s / slope for e, s in low) / len(low)
    at = plot(c, (1.6, 1.4, 12.6, 7.0), (0, 0.8), (0, 450), (0, 0.2, 0.4, 0.6, 0.8), (0, 100, 200, 300, 400), "strain in percent", "stress in MPa")
    for e, s in thin(p, 0.0001, 0.008):
        dot(c, *at(100 * e, s), colour=TINTS["steel-4130"], r=0.06)
    c.segment(at(zero, 0), at(zero + 420 / slope, 420), color=PULL, width=1.4)
    c.segment(at(zero + 0.2, 0), at(zero + 0.2 + 420 / slope, 420), color=CRACK, width=1.4, dash="dashed")
    y, x = n["yield"], zero + 0.2 + n["yield"] / slope
    u, v = at(x, y)
    c.segment((at(0, 0)[0], v), (u, v), color="mutedtext", width=0.9, dash="dotted")
    c.circle((u, v), 0.17, fill=None, color=CRACK, width=1.8, layer=MARK)
    words(c, *at(x + 0.02, y - 32), [r"\textbf{yield strength}", f"{y:.0f} MPa"], pos="right")
    s0 = 34 / slope
    a, b = at(zero + s0, 34), at(zero + 0.2 + s0, 34)
    c.path([a, b], arrow="<->", color="ink", width=1.1)
    words(c, (a[0] + b[0]) / 2, a[1] + 0.27, r"0.2\,\%")
    words(c, *at(0.30, 425), "the straight part, drawn on", pos="right", colour=PULL)
    words(c, *at(0.36, 130), "the same line, moved to the right", pos="right", colour=CRACK)
    says(c, 13.35, 0.25, "measured, with two lines of our own")
