"""M2, Chapter 7, fig:rtb-error. The wrong idea, one thick level, beside a ladder with many rungs."""

from _m2_bands import ANTI, BAND, BOND, FULL, chain, figure, ladder, page, say, tint


@figure("m2-07-error-one-wide-level", size=(FULL, 2.6), kind="drawing",
        alt="Left, crossed out: a thick grey block, called one level, with electrons that float in it. Right, with a tick: a ladder with thirty thin rungs between the same two ends, "
            "a few of them enlarged, each with two electrons.")
def error(c):
    page(c, FULL, 2.6)
    c.polygon([(1.6, 1.5), (4.8, 1.5), (4.8, 5.1), (1.6, 5.1)], color="muted", width=0.8, fill=tint("#6B7280", 0.6))
    for x, y in ((2.1, 2.0), (3.6, 2.4), (4.4, 1.9), (2.7, 3.1), (4.1, 3.3), (2.2, 3.9)):
        c.circle((x, y), 0.09, color=None, fill="#111827")
    c.segment((1.3, 1.2), (5.1, 5.4), color=ANTI, width=2.4)
    c.segment((1.3, 5.4), (5.1, 1.2), color=ANTI, width=2.4)
    say(c, 3.2, 0.6, "one thick level, blurred electrons", color=ANTI)
    ladder(c, 8.0, 3.3, 0.92, chain(30), electrons=30, w=1.8, thin=True, width=1.0)
    c.segment((8.9, 2.4), (10.4, 1.7), color="muted", width=0.7, dash="dashed")
    c.segment((8.9, 2.8), (10.4, 4.7), color="muted", width=0.7, dash="dashed")
    c.polygon([(10.4, 1.7), (12.8, 1.7), (12.8, 4.7), (10.4, 4.7)], color="muted", width=0.8)
    for y in (2.1, 2.75, 3.45, 4.15):
        c.segment((10.8, y), (12.4, y), color="#111827", width=2.0)
        for k, s in ((11.4, 1), (11.8, -1)):
            c.path([(k, y - 0.2 * s), (k, y + 0.2 * s)], color=BAND, width=1.0, arrow="->")
    say(c, 9.6, 0.6, "many sharp levels, two seats in each", color=BOND)
