"""E3, Chapter 11, fig:hur-problem-can. The record of a test can, and the worth of each five minutes at 121 degrees. Invented data."""

from _e3_11 import COMPUTED, FULL, HEAT, dashed, dot, figure, graph, page, tint, words

RECORD = (40, 62, 88, 104, 113, 117, 119, 104, 70)


@figure("e3-11-problem-can-record", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Two graphs over the same time from 0 to 40 minutes. Above, the temperature in the middle of a can: 40, 62, 88, 104, 113, 117, "
            "119, 104 and 70 degrees. Below, bars for the worth of each five minutes at 121 degrees. Only the bars at 20, 25 and 30 "
            "minutes are large, and the one at 30 minutes is the largest. Invented data.")
def can(c):
    page(c, FULL, 3.5)
    worth = [5 * 10 ** ((t - 121) / 10) for t in RECORD]
    assert abs(sum(worth) - 6.14) < 0.01
    f = graph(c, (-3, 43), (20, 130), (1.4, 4.75, 12.0, 8.1), [], [40, 80, 121], "", "middle of the can, °C", up=0.35)
    dashed(c, f.P((-3, 121)), f.P((43, 121)), HEAT)
    f.trace([5 * k for k in range(9)], RECORD, HEAT, 1.8)
    for k, t in enumerate(RECORD):
        dot(c, f.P((5 * k, t)), "open", HEAT)
    q = graph(c, (-3, 43), (0, 3.6), (1.4, 1.3, 12.0, 3.75), [5 * k for k in range(9)], [0, 1, 2, 3], "time in minutes", "worth in minutes at 121 °C")
    for k, w in enumerate(worth):
        a, b = q.P((5 * k - 1.8, 0)), q.P((5 * k + 1.8, w))
        if w > 0.01:
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(COMPUTED, 0.5), color=COMPUTED, width=1.0)
    words(c, 13.3, 8.5, "invented", pos="left", color="mutedtext")
