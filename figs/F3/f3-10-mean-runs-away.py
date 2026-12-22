"""F3, Chapter 10, fig:odd-mean-runs-away. One of five readings moves out; the mean follows and the median stays."""

from _f3_10 import FAR, FLOUR, MID, READ, mean, median, near

from chb.figlib import FULL, figure

FOUR = FLOUR[:4]
PLACES = (3.7, 12, 28.95)


@figure("f3-10-mean-runs-away", size=(FULL, 2.7), kind="graph",
        alt="Three number lines from 0 to 30 with five dots each. Four dots stay at 2.9, 3.1, 3.4 and 3.4. The fifth stands at 3.7, "
            "then at 12, then at 28.95. The mean, a triangle below the line, moves from 3.3 to 4.96 and to 8.35. The median, a "
            "line above, stays at 3.4.")
def mean_runs_away(c):
    assert sorted(FOUR) == [2.9, 3.1, 3.4, 3.4]
    assert [near(mean([*FOUR, x]), m, 2) for x, m in zip(PLACES, (3.3, 4.96, 8.35), strict=True)] == [True] * 3
    assert all(median([*FOUR, x]) == 3.4 for x in PLACES)

    def x(v):
        return 0.42 * v
    for k, far in enumerate(PLACES):
        y = 4.4 - 2.2 * k
        c.segment((x(0), y), (x(30), y), width=0.6)
        for t in range(0, 31, 5):
            c.tick((x(t), y))
            if k == 2:
                c.label((x(t), y), str(t), pos="below", size="footnotesize", tick=True, gap=15)
        for v, h in ((2.9, 0), (3.1, 1), (3.4, 0), (3.4, 1)):
            c.point((x(v), y + 0.14 + 0.2 * h), color=READ, r=2.8)
        c.point((x(far), y + (0.54 if far == 3.7 else 0.14)), color=FAR, r=2.8)
        if k:
            c.arrow((x(PLACES[0]) + 0.35, y + 0.75), (x(far), y + 0.75), color="muted", width=0.7)
        c.segment((x(3.4), y), (x(3.4), y + 1.0), color=MID, width=1.1)
        c.text((x(3.4), y + 1.0), "median 3.4" if k == 0 else "3.4", pos="above", color=MID, gap=2)
        m = mean([*FOUR, far])
        c.polygon([(x(m), y), (x(m) - 0.16, y - 0.3), (x(m) + 0.16, y - 0.3)], fill=FAR, color=FAR, width=0.4)
        if k < 2:
            c.text((x(m) + 0.2, y - 0.2), f"mean {m:.2f}".rstrip("0"), pos="right", color=FAR, gap=2)
        else:
            c.text((x(m) + 0.12, y - 0.27), f"mean {m:.2f}", pos="right", color=FAR, gap=2)
