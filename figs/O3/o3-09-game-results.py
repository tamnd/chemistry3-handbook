"""O3, Chapter 9, fig:cuh-game-results. The mean number of counters through B against the chance that the door gives a new room."""

from _o3_09 import A_INK, computed, graph, math, page, say, through_b

from chb.figlib import FULL, figure

POINTS = ((0.01, "3.8"), (0.03, "5.2"), (0.1, "8.6"), (0.3, "13.1"), (1, "17.1"))
assert all(f"{through_b(w):.1f}" == t for w, t in POINTS) and round(through_b(0), 1) == 3.0


@figure("o3-09-game-results", size=(FULL, 2.7), kind="graph",
        alt="A graph. The mean number of 20 counters that leave through B, computed, against the part of the rounds in which a counter may "
            "change its room, on powers of ten. Closed door: 3.0. At 0.01 it is 3.8, at 0.03 5.2, at 0.1 8.6, at 0.3 13.1 and at 1 17.1.")
def views(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.5, 1.35, 9.8, 5.8), (-3, 0), (0, 20), "chance of a new room in a round", "counters through B, of 20, mean", (-3, -2, -1, 0), (0, 5, 10, 15, 20), ["0.001", "0.01", "0.1", "1"])
    f.curve(lambda w: through_b(10 ** w), -3, 0, color="accent", width=1.7)
    for w, t in POINTS:
        p = f(math.log10(w), through_b(w))
        computed(c, *p, r=0.09)
        say(c, p[0] - 0.15, p[1] + 0.27, t, pos="left")
    c.segment(tuple(f(-3, 3)), tuple(f(0, 3)), color=A_INK, width=1.1, dash="dashed")
    say(c, 10.1, f(0, 17.1)[1], "game 1: 17.1", pos="right", color="accent")
    say(c, 10.1, f(0, 3)[1], "game 2: 3", pos="right", color=A_INK)
    say(c, 10.1, 3.75, "computed,", pos="right", color="mutedtext")
    say(c, 10.1, 3.3, "not played", pos="right", color="mutedtext")
