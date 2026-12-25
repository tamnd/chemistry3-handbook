"""P5, Chapter 8, fig:fcp-weights. The weights for four means, and the four sums laid in one line each."""

from _p5_08 import FULL, GREY, JUMP, Frame, W, axes, figure, page, say, says, tint, weight

H = 3.1


@figure("p5-08-weights-add-to-one", size=(FULL, H), kind="graph",
        alt="Four sets of bars for means of 0.5, 1, 3 and 8 steps. For 0.5 the first bar is the largest, for 1 the first two are equal, for 3 the bars 2 and 3 are the largest, for 8 the bars 7 and 8. Below, the bars of each set are laid end to end, and all four lines have the same length.")
def draw(c):
    page(c, FULL, H)
    means = (0.5, 1, 3, 8)
    for k, m in enumerate(means):
        left = 0.95 + 3.2 * k
        f = Frame(c, (-0.8, 15.5), (0, 0.65), (left, 3.75, left + 2.8, 7.0))
        axes(c, f, (0, 5, 10, 15), (0, 0.2, 0.4, 0.6) if k == 0 else (), left=k == 0)
        for v in range(16):
            if weight(v, m) > 0.002:
                c.segment(f(v, 0), f(v, weight(v, m)), color=JUMP, width=3.2)
        say(c, left + 2.7, 6.75, f"mean {m:g}", pos="left")
        y = 2.35 - 0.48 * k
        x = 2.6
        for v in range(24):
            w = 10.2 * weight(v, m)
            c.polygon([(x, y - 0.15), (x + w, y - 0.15), (x + w, y + 0.15), (x, y + 0.15)], color="white", width=0.5, fill=JUMP if v % 2 == 0 else tint(JUMP, 0.55))
            x += w
        assert abs(x - 12.8) < 0.01
        say(c, 2.4, y, f"mean {m:g}", pos="left")
    say(c, 0.9, 7.35, "weight", color="mutedtext")
    say(c, 13.2, 3.0, "step $v'$ of the upper state", pos="left", color="mutedtext")
    say(c, 0.6, 2.9, "all bars of a set, end to end", color="mutedtext")
    say(c, 2.6, 0.45, "0", pos="center", size="footnotesize")
    say(c, 12.8, 0.45, "1", pos="center", size="footnotesize")
    says(c, 12.3, 0.4, "computed")
