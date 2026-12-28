"""M3, Chapter 4, section 4. The stress beside a round hole, and the account of the missing force."""

# names
from _m3 import CRACK, GREY, LINE, PULL, line, mark, page, plot, says, words

from chb.figlib import FILL, FULL, figure, tint
# end

H = 3.1


@figure("m3-04-three-at-a-hole", size=(FULL, H), aspect="auto", kind="graph",
        alt="The stress beside a round hole, as a multiple of the stress far away, against the distance from the middle of the hole in units of its radius. At the edge of the hole the curve stands at 3. It falls to 1.52 at one and a half radii, 1.22 at two, 1.07 at three and is nearly 1 at five. The shaded area between the curve and the line at 1 is as large as the shaded rectangle over the hole, one radius wide and 1 high.")
def three(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.45, 12.7, 6.6), (0, 5), (0, 3.2), (0, 1, 2, 3, 4, 5), (0, 1, 2, 3), "distance from the middle, in radii of the hole", "stress, as a multiple of the stress far away")

    def f(x):
        return 1 + 0.5 / x**2 + 1.5 / x**4

    pts = [(1 + 4 * i / 160, f(1 + 4 * i / 160)) for i in range(161)]
    c.path([at(1, 1), *[at(u, v) for u, v in pts], at(5, 1)], closed=True, color=None, width=0, fill=tint(CRACK, 0.75), layer=FILL)
    c.path([at(0, 0), at(1, 0), at(1, 1), at(0, 1)], closed=True, color=GREY, width=1.0, dash="dashed", fill=tint(PULL, 0.85), layer=FILL)
    line(c, at, pts, colour=CRACK, width=2.2)
    c.segment(at(0, 1), at(5, 1), color=PULL, width=1.2, dash="dashed")
    c.segment(at(1, 0), at(1, 3), color=LINE, width=1.4)
    words(c, *at(0.5, 0.5), ["the hole", "carries nothing"], line=0.42)
    for u in (1, 1.5, 2, 3, 5):
        mark(c, *at(u, f(u)), colour=CRACK)
    for u, t in ((1, "3"), (1.5, "1.52"), (2, "1.22"), (3, "1.07")):
        words(c, *at(u + 0.05, f(u) + 0.13), t, pos="right")
    words(c, *at(2.35, 2.1), ["the two areas are equal: what the hole", "does not carry, its neighbours carry"], pos="right", line=0.42)
    words(c, *at(4.3, 0.8), "without a hole", colour=PULL)
    says(c, 13.35, 0.22, "computed")
