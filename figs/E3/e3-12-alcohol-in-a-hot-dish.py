"""E3, Chapter 12, fig:mbc-hot-dish. How much of the alcohol is left in a dish, from the data set alcohol-in-dishes."""

from _e3_12 import (
    ALCOHOL,
    FULL,
    dot,
    figure,
    graph,
    page,
    retained,
    tint,
    words,
)


@figure("e3-12-alcohol-in-a-hot-dish", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Left, four bars show the alcohol that is left: 85 percent when it goes into a boiling liquid that is taken off the "
            "heat, 75 percent after flaming, 70 percent after a night without heat, 45 percent after baking without stirring. "
            "Right, six dots fall from 40 percent at a quarter of an hour over 25 percent at one hour to 5 percent at two and a "
            "half hours.")
def alcohol_in_a_hot_dish(c):
    page(c, FULL, 2.6)
    rows = retained()
    f = graph(c, (0, 100), (0, 4), (0.5, 1.35, 6.5, 5.65), [0, 25, 50, 75, 100], [], r"alcohol left in \%", "without a series of times")
    BARS = (("added to boiling", "into boiling liquid, off the heat"), ("flamed", "flamed"), ("no heat", "no heat, one night"), ("baked", "baked 25 min, not stirred"))
    for k, (key, says) in enumerate(BARS):
        v = next(r[2] for r in rows if r[0].startswith(key))
        p, q = f.P((0, 3 - k + 0.1)), f.P((v, 3 - k + 0.5))
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(ALCOHOL, 0.45), color=ALCOHOL, width=1.0)
        words(c, q[0] - 0.12, (p[1] + q[1]) / 2, f"{v:.0f}", "left")
        words(c, p[0] + 0.1, q[1] + 0.24, says, "right")
    time = [(h, v) for way, h, v in rows if way == "baked or simmered"]
    assert time == [(0.25, 40), (0.5, 35), (1, 25), (1.5, 20), (2, 10), (2.5, 5)]
    e = graph(c, (0, 3), (0, 100), (7.9, 1.35, 13.1, 5.65), [0, 1, 2, 3], [0, 25, 50, 75, 100], "hours in the oven or on the stove", "stirred in, then cooked")
    e.trace([h for h, v in time], [v for h, v in time], tint(ALCOHOL, 0.4), 1.2, "dashed")
    for h, v in time:
        dot(c, e.P((h, v)), r=0.12)
    words(c, e.P((0.4, 0))[0], e.P((0, 47))[1], "15 min: 40", "right")
    words(c, e.P((1.15, 0))[0], e.P((0, 31))[1], "1 h: 25", "right")
    words(c, e.P((2.2, 0))[0], e.P((0, 15))[1], "2.5 h: 5", "right")
