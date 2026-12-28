"""Q2, Chapter 9, fig:spr-two-seeds. The way of one ball in two quiet runs, and the temperature of both."""

from _q2_09 import FIELD, FULL, HYBRID, argon, computed, graph, page, through, words

from chb.figlib import figure


@figure("q2-09-two-seeds-two-runs", size=(FULL, 2.9), kind="graph",
        alt="Left: the way of the same ball in two runs over twenty picoseconds, drawn as two crooked lines that start at one point and end at different "
            "places. Right: the mean of the temperature from the start up to each moment. Both lines shake at first and come to 86.4 and 87.8 kelvin.")
def fig(c):
    page(c, FULL, 2.9)
    p = argon("paths")
    f = graph(c, (1.5, 1.5, 6.3, 6.1), (-0.3, 0.3), (-0.3, 0.3), (-0.2, 0, 0.2), (-0.2, 0, 0.2), "x / nm", "y / nm", xat=-0.3, yat=-0.3)
    for k, hue in ((1, FIELD), (2, HYBRID)):
        line = [(r[f"seed_{k}_x_nm"] - p[0][f"seed_{k}_x_nm"], r[f"seed_{k}_y_nm"] - p[0][f"seed_{k}_y_nm"]) for r in p]
        assert all(abs(x) < 0.3 and abs(y) < 0.3 for x, y in line), (max(line), min(line), min(q[1] for q in line), max(q[1] for q in line))
        c.path([f(*q) for q in line], color=hue, width=1.0)
        computed(c, [f(*line[-1])], color=hue)
    q = argon("quiet")
    g = graph(c, (8.4, 1.5, 12.8, 6.1), (0, 20), (75, 100), (0, 10, 20), (80, 90, 100), "time / ps", "mean temperature / K")
    for k, hue in ((1, FIELD), (2, HYBRID)):
        s, line = 0.0, []
        for i, r in enumerate(q):
            s += r[f"temperature_seed_{k}_K"]
            line.append((r["time_ps"], s / (i + 1)))
        assert round(line[-1][1], 1) == {1: 86.4, 2: 87.8}[k], line[-1]
        through(c, g, line, color=hue, width=1.4)
    words(c, 11.5, 5.7, "seed 1", color=FIELD, pos="right")
    words(c, 11.5, 5.2, "seed 2", color=HYBRID, pos="right")
