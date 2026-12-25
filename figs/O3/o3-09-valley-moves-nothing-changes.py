"""O3, Chapter 9, fig:cuh-valley-moves. Three molecules with the same two passes and valley B at three heights."""

from _o3_09 import PA, PB, hills, level, model, page, ratio, say, shares

from chb.figlib import FULL, figure

assert [round(ratio(v)) for v in (0, 4, 12)] == [1, 5, 127] and round(ratio(5.7)) == 10


@figure("o3-09-valley-moves-nothing-changes", size=(FULL, 2.55), kind="energy-profile",
        alt="Three energy curves with the same two passes at 80 and 74.3 kilojoules per mole. Valley B lies 0, 4 and 12 higher than valley "
            "A. The shares A to B are 1 to 1, 5 to 1 and 127 to 1. The products P A to P B are 1 to 10 each time.")
def views(c):
    page(c, FULL, 2.55)
    for k, (v, s) in enumerate(((0, "1 : 1"), (4, "5 : 1"), (12, "127 : 1"))):
        x = 0.15 + 4.5 * k
        f = hills(c, (x + 0.3, 2.0, x + 3.9, 5.5), 0, v, 38 if v < 12 else 42, 80, 74.3, -36, 86, width=1.5)
        top, low_ = f(2, 80), f(8.4, 74.3)
        level(c, tuple(top), (f(6.2, 0)[0], top[1]))
        level(c, tuple(low_), (f(4.2, 0)[0], low_[1]))
        m = f(5.2, 0)[0]
        c.arrow((m, top[1] + 0.55), (m, top[1] + 0.02), color="accent", width=1.3)
        c.arrow((m, low_[1] - 0.55), (m, low_[1] - 0.02), color="accent", width=1.3)
        say(c, x + 2.1, 6.1, f"valley B at {v} kJ/mol")
        say(c, x + 2.1, 1.4, f"shares A : B = {s}")
        say(c, x + 2.1, 0.85, PA + " : " + PB + " = 1 : 10", color="accent")
    model(c, 13.3, 0.25)
