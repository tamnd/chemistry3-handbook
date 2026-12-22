"""F3, Chapter 10, fig:odd-problem-after-lunch. Six titrations of one sample against the time of the day."""

from _f3_10 import READ, farthest, limit, mean, near, stdev

from chb.figlib import WIDE, figure

RUNS = ((9 + 10 / 60, 25.12), (9 + 25 / 60, 25.16), (9 + 40 / 60, 25.13), (13 + 5 / 60, 25.42), (13 + 20 / 60, 25.44), (13 + 35 / 60, 25.41))


@figure("f3-10-problem-after-lunch", size=(WIDE, 2.2), kind="graph", aspect="auto",
        alt="Volume in millilitres against the time of day. Three dots stand near 25.14 between 9.10 and 9.40 in the morning. Three dots stand "
            "near 25.42 between 13.05 and 13.35.")
def after_lunch(c):
    v = [y for _, y in RUNS]
    assert near(mean(v), 25.28, 2) and near(stdev(v), 0.158, 3) and near(farthest(v), 1.01, 2) and near(limit(6), 1.887, 3)
    c.segment((8.6, 25.0), (14, 25.0), width=0.6)
    c.segment((8.6, 25.0), (8.6, 25.5), width=0.6)
    for t in range(9, 15):
        c.tick((t, 25.0))
        c.label((t, 25.0), str(t), pos="below", size="footnotesize", tick=True)
    for y in (25.0, 25.1, 25.2, 25.3, 25.4, 25.5):
        c.tick((8.6, y), direction=(1, 0))
        c.label((8.6, y), f"{y:.1f}", pos="left", size="footnotesize", tick=True)
    for p in RUNS:
        c.point(p, color=READ, r=3)
    c.text((8.2, 25.57), "volume, in mL", pos="right", gap=0)
    c.text((11.3, 24.89), "hour of the day", pos="center", gap=0)
