"""O3, Chapter 7, fig:ham-five-slopes. Five invented slopes, each with what it says about the place near the ring."""

from _o3_07 import FULL, GREY, POOR, RATE_NAME, RICH, SIGMA_NAME, figure, graph, line, model, page, say


@figure("o3-07-slope-as-a-question", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A model: five lines through one point with the slopes plus 2.5, plus 1, 0, minus 1 and minus 4. Beside them the meaning. Plus "
            "2.5: much more minus near the ring. Plus 1: more minus, as in the acids. 0: nothing changes there. Minus 1: a little less "
            "minus. Minus 4: a plus beside the ring.")
def slope_as_a_question(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.1, 1.0, 6.4, 6.05), (-0.5, 0.5), (-2, 2), SIGMA_NAME, RATE_NAME, [-0.4, 0, 0.4], [-2, 0, 2], yd=0, grid=False)
    rows = ((2.5, "$+2.5$", "much more minus near the ring", RICH), (1.0, "$+1$", "more minus, as in the acids", RICH),
            (0.0, "$0$", "nothing changes there", GREY), (-1.0, "$-1$", "a little less minus", POOR),
            (-4.0, "$-4$", "a plus beside the ring", POOR))
    ends = (1.5, 0.75, 0.0, -0.75, -1.7)
    for (slope, number, words, colour), goal in zip(rows, ends, strict=True):
        x = min(0.45, 1.9 / abs(slope)) if slope else 0.45
        line(c, f, slope, 0, -x, x, colour, 1.8 if abs(slope) > 1 else 1.3)
        p, q = f(x, slope * x), (7.35, f(0, goal)[1])
        c.segment((p[0] + 0.08, p[1]), (q[0] - 0.1, q[1]), color=colour, width=0.5, dash="dotted")
        say(c, q[0], q[1], number, colour, "right")
        say(c, q[0] + 1.15, q[1], words, "ink", "right")
    say(c, 7.35, 6.05, r"$\rho$", pos="right")
    say(c, 8.5, 6.05, "the place near the ring", "mutedtext", "right")
    model(c, 13.2, 0.4)
