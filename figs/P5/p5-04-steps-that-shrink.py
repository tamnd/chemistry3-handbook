"""P5, Chapter 4, fig:shk-steps-shrink. The five lowest rungs of hydrogen chloride beside a ladder with equal steps."""

import itertools

from _p5_04 import FULL, GREY, SHAKE, Frame, figure, page, places, say, says, upright

H = 2.7


@figure("p5-04-steps-that-shrink", size=(FULL, H), kind="drawing",
        alt="Two ladders. Left the ladder of hydrogen chloride with the steps 2886, 2782, 2679 and 2576. Right a ladder of a perfect spring with four steps of 2886. Its fourth rung stands 621 higher.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 1), (0, 11600), (1.7, 0.85, 12.9, 6.0))
    upright(c, f, (0, 2000, 4000, 6000, 8000, 10000), "", form="{:,}", grid=False)
    say(c, 0.1, 6.55, "height above the lowest rung, cm⁻¹", color="mutedtext")
    heights = [0.0, *places("HCl")]
    assert [round(b - a) for a, b in itertools.pairwise(heights)] == [2886, 2782, 2679, 2576]
    for v, (e, p) in enumerate(zip(heights, [heights[1] * n for n in range(5)], strict=True)):
        c.segment(f(0.1, e), f(0.42, e), color=SHAKE, width=1.8)
        c.segment(f(0.6, p), f(0.86, p), color=GREY, width=1.4)
        c.segment(f(0.42, e), f(0.6, p), color="light", width=0.9, dash="dashed")
        say(c, *(f(0.86, p) + (0.15, 0)), f"$v = {v}$" if v == 0 else str(v))
        if v:
            c.arrow(f(0.17, heights[v - 1]), f(0.17, e), color=SHAKE, width=1.1)
            say(c, *(f(0.19, (heights[v - 1] + e) / 2)), str(round(e - heights[v - 1])), color=SHAKE, size="normalsize")
            c.arrow(f(0.68, p - heights[1]), f(0.68, p), color=GREY, width=1.0)
            say(c, *(f(0.7, p - heights[1] / 2)), "2886", color=GREY)
    say(c, *(f(0.26, 0) - (0, 0.4)), "hydrogen chloride", pos="center", size="normalsize", color=SHAKE)
    say(c, *(f(0.73, 0) - (0, 0.4)), "a perfect spring", pos="center", size="normalsize", color=GREY)
    says(c, 13.3, 6.55, "calculated from four lines")
