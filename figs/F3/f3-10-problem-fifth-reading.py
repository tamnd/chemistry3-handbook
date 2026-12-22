"""F3, Chapter 10, fig:odd-problem-fifth-reading. The mean of five readings against the fifth, and the range of the other four."""

from _f3_10 import FAR, FLOUR, MID, READ, mean, median, near, tint

from chb.figlib import WIDE, figure

FOUR = sorted(FLOUR[:4])


@figure("f3-10-problem-fifth-reading", size=(WIDE, 2.6), kind="graph", aspect="auto",
        alt="The mean of five readings, a straight rising line, against the value of the fifth reading from 0 to 10. A level band from 2.9 to 3.4 "
            "marks the other four readings. The line enters the band from below and leaves it above. A second line, the median, is "
            "level at 3.1 on the left and at 3.4 on the right.")
def fifth_reading(c):
    assert FOUR == [2.9, 3.1, 3.4, 3.4] and near(mean(FOUR), 3.2, 6)
    c.polygon([(0, 2.9), (10, 2.9), (10, 3.4), (0, 3.4)], fill=tint(READ, 0.75), color=tint(READ, 0.75), width=0.2)
    c.segment((0, 2.2), (10, 2.2), width=0.6)
    c.segment((0, 2.2), (0, 4.9), width=0.6)
    for t in range(0, 11, 2):
        c.tick((t, 2.2))
        c.label((t, 2.2), str(t), pos="below", size="footnotesize", tick=True)
    for t in (2.5, 3.0, 3.5, 4.0, 4.5):
        c.tick((0, t), direction=(1, 0))
        c.label((0, t), f"{t:.1f}", pos="left", size="footnotesize", tick=True)
    c.segment((0, mean([*FOUR, 0])), (10, mean([*FOUR, 10])), color=FAR, width=1.4)
    steps = [0, 3.1, 3.4, 10]
    c.polyline([(x, median([*FOUR, x])) for x in steps], color=MID, width=1.2, dash="dashed")
    c.text((8.0, mean([*FOUR, 8.0])), "mean of all five", pos="left", color=FAR, gap=18)
    c.text((7.6, 3.4), "median of all five", pos="below", color=MID, gap=3)
    c.text((5.0, 3.0), "the other four", pos="center", color=READ, gap=0)
    c.text((5, 1.75), "fifth reading, in µg/g", pos="center", gap=0)
    c.text((-0.6, 5.1), "result, in µg/g", pos="right", gap=0)
