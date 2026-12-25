"""O3, Chapter 9, fig:cuh-middle-case-in-time. The ratio of all product made so far, for four doors."""

from _o3_09 import INKS, PA, PB, computed, graph, math, model, np, page, ratio, say, so_far

from chb.figlib import FULL, figure


@figure("o3-09-middle-case-in-time", size=(FULL, 2.8), kind="graph",
        alt="A graph. The ratio P B to P A of all product made so far against time from a thousandth of a second to 100 seconds, on powers "
            "of ten. All curves begin at 10. The wide door with 1000 per second stays there. The door with 10 falls to 5.3. The door with "
            "1 falls over 6.5 and 1.8 to 1.1. The closed door falls to 0.1.")
def views(c):
    page(c, FULL, 2.8)
    times = np.logspace(-3, 2, 120)
    f = graph(c, (1.5, 1.35, 9.6, 5.9), (-3, 2), (0, 11), "time, s", "ratio " + PB + " : " + PA + " so far", range(-3, 3), (0, 2, 4, 6, 8, 10), ["0.001", "0.01", "0.1", "1", "10", "100"])
    for (d, words), ink, dash in zip(((1000, "wide door, 1000 per s"), (10, "10 per s"), (1, "1 per s"), (0, "closed")), ("#0F6868", INKS[0], INKS[1], INKS[2]),
                                     ("solid", "dashed", "dash dot", "dotted"), strict=True):
        f.curve((list(np.log10(times)), list(so_far(d, times))), color=ink, width=1.7, dash=dash)
        y = {1000: 9.9, 10: 5.3, 1: 1.45, 0: 0.2}[d]
        say(c, 9.85, f(0, y)[1], words, pos="right", color=ink)
    for t, d in ((0.1, 1), (1, 1)):
        v = float(so_far(d, (t,))[0])
        p = f(math.log10(t), v)
        computed(c, *p, colour=INKS[1], r=0.09)
        say(c, p[0] + (0.15 if t == 1 else -0.16), p[1] + (0.22 if t == 1 else -0.12), f"{v:.1f}", pos="right" if t == 1 else "left", color=INKS[1])
    model(c, 13.3, 0.25)
