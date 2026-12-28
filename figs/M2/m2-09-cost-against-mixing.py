"""Cost and gain of empty places in salt at 1000 K, and their sum ten times larger. The moving twin is interactive/cost-against-mixing."""

from _m2_vac import *

T = 1000


@figure("m2-09-cost-against-mixing", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two graphs against the share of empty places, from 0 to 14 in a million, at 1000 K. Left: the cost is a straight line that rises to 2.9 joule for each mole of salt. The gain from mixing is a curve that begins steeper than the line and bends down towards it. Right: the cost minus the gain falls at first, is lowest at 4.6 in a million with minus 0.076 joule, and is above zero from 12 in a million on.")
def valley(c):
    page(c, FULL, 2.9)
    at = plot(c, 1.1, 1.5, 5.0, 4.8, (0, 14), (0, 3), [0, 5, 10], [0, 1, 2, 3], "empty places in a million", "J for one mole of salt", below=0.85)
    curve(c, at, lambda x: cost(x * 1e-6), 0, 14, ROSE, 2.2)
    curve(c, at, lambda x: gain(x * 1e-6, T), 0, 14, TEAL, 2.2, 160)
    words(c, *at(9.2, 1.45), "cost", "right", ROSE)
    words(c, *at(4.6, 2.2), "gain from mixing", "center", TEAL)
    a2 = plot(c, 8.2, 1.5, 5.0, 4.8, (0, 14), (-0.1, 0.1), [0, 5, 10], [-0.1, -0.05, 0, 0.05, 0.1], "empty places in a million", "cost minus gain", ywords=["$-0.10$", "$-0.05$", "0", "0.05", "0.10"], below=0.85)
    c.segment(a2(0, 0), a2(14, 0), color=EDGE, width=0.9)
    curve(c, a2, lambda x: cost(x * 1e-6) - gain(x * 1e-6, T), 0, 14, "ink", 2.2, 200)
    low = share(T, 0)
    c.circle(a2(low * 1e6, cost(low) - gain(low, T)), 0.11, fill=AMBER, color=AMBER)
    words(c, *a2(low * 1e6, -0.045), "4.6 in a million", "center", AMBER)
    note(c, 13.45, 0.2, "computed for 1000 K, model")
