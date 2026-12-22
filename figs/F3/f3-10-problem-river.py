"""F3, Chapter 10, fig:odd-problem-river. The oxygen in a river over three days, and what a program lets through."""

import math

from _f3_10 import FAR, READ, mean, near, tint

from chb.figlib import FULL, figure

HOURS = [6.5 + 3.2 * math.cos(2 * math.pi * (h - 16) / 24) for h in range(72)]
CUT = 4.0


@figure("f3-10-problem-river", size=(FULL, 2.4), kind="graph", aspect="auto",
        alt="Oxygen in a river in milligrams per litre against time over three days, one dot for each hour. It swings between 3.3 at four in the "
            "morning and 9.7 at four in the afternoon. A dashed line marks 4. The five dots below it in each night are empty rings.")
def river(c):
    kept = [v for v in HOURS if v >= CUT]
    assert near(min(HOURS), 3.3, 6) and near(max(HOURS), 9.7, 6) and near(mean(HOURS), 6.5, 6) and near(mean(kept), 7.3, 1)
    assert [h for h in range(24) if HOURS[h] < CUT] == [2, 3, 4, 5, 6]
    for d in range(3):
        c.polygon([(24 * d, 0), (24 * d + 6, 0), (24 * d + 6, 10.5), (24 * d, 10.5)], fill=tint("ink", 0.92), color=tint("ink", 0.92), width=0.2)
        c.polygon([(24 * d + 18, 0), (24 * d + 24, 0), (24 * d + 24, 10.5), (24 * d + 18, 10.5)], fill=tint("ink", 0.92),
                  color=tint("ink", 0.92), width=0.2)
        c.text((24 * d + 12, 11.2), f"day {d + 1}", pos="center", gap=0)
    c.segment((0, 0), (72, 0), width=0.6)
    c.segment((0, 0), (0, 10.5), width=0.6)
    for t in range(0, 73, 12):
        c.tick((t, 0))
        c.label((t, 0), str(t % 24), pos="below", size="footnotesize", tick=True)
    for v in (0, 2, 4, 6, 8, 10):
        c.tick((0, v), direction=(1, 0))
        c.label((0, v), str(v), pos="left", size="footnotesize", tick=True)
    c.segment((0, CUT), (72, CUT), color=FAR, width=0.9, dash="dashed")
    for h, v in enumerate(HOURS):
        c.point((h, v), color=READ if v >= CUT else FAR, hollow=v < CUT, r=1.9)
    c.text((36, -2.4), "hour of the day", pos="center", gap=0)
    c.text((-3, 12.3), "oxygen, in mg/L", pos="right", gap=0)
