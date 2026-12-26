"""M1, Chapter 7: error radicals are used up."""

import math

from _m1_07 import GREY, KD, ONE, cross, graph, hook, page, words

from chb.figlib import FULL, figure


H = 2.2


@figure("m1-07-error-radicals-are-used-up", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs of the starter that is left in percent against time in hours. Left, crossed out: a flat line at 100, with the word catalyst. Right, with a hook: a curve that falls to 50 at "
            "17.5 hours and to 25 at 35 hours.")
def used_up(c):
    page(c, FULL, H)
    half = math.log(2) / KD / 3600
    assert round(half, 1) == 17.5
    for x0, title in ((1.35, "a catalyst that stays"), (8.0, "a starter that is used up")):
        f = graph(c, (0, 52), (0, 110), (x0, 1.15, x0 + 5.2, 4.3), (0, 10, 20, 30, 40, 50), (0, 50, 100), "time in hours", "")
        words(c, x0 + 2.4, 4.85, title)
        if x0 < 2:
            c.path([f(0, 100), f(52, 100)], color=GREY, width=1.9)
            cross(c, x0 + 5.0, 4.85)
            words(c, *f(26, 72), "percent that is left", "mutedtext")
        else:
            f.curve(lambda t: 100 * math.exp(-3600 * KD * t), 0, 52, color=ONE, width=1.9)
            c.path([f(half, 0), f(half, 50), f(0, 50)], color="ink", width=0.9, dash="dashed")
            words(c, *f(half + 2, 62), "half after 17.5 h", pos="right")
            hook(c, x0 + 5.0, 4.85)
