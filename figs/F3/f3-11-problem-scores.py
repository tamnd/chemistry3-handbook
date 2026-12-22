"""F3, Chapter 11, fig:man-problem-scores. Five results on an axis, to be read by the reader."""

from _f3_11 import IN, KNOWN

from chb.figlib import WIDE, figure

VALUES = {"A": 48.5, "B": 57.5, "C": 51.0, "D": 39.5, "E": 45.5}


@figure("f3-11-problem-scores", size=(WIDE, 1.9), kind="graph",
        alt="Five rows with one dot each on an axis from 36 to 62 with a line for each unit. A stands at 48.5, B at 57.5, C at 51, D at 39.5 and E at "
            "45.5. A green line marks 50.")
def problem_scores(c):
    def x(v):
        return 5.2 * (v - 36) / 26
    for t in range(36, 63):
        c.segment((x(t), 0), (x(t), 1.75), color="muted", width=0.2)
        if t % 5 == 0:
            c.segment((x(t), 0), (x(t), 1.75), color="muted", width=0.7)
            c.label((x(t), 0), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    c.segment((x(50), 0), (x(50), 1.75), color=KNOWN, width=1.6)
    c.text((x(50), 1.75), "known value", pos="above", color=KNOWN)
    for k, (name, v) in enumerate(VALUES.items()):
        y = 1.55 - 0.33 * k
        c.text((0, y), name, pos="left", gap=6)
        c.point((x(v), y), color=IN, r=3.4)
    c.text((x(49), -0.42), "result, mg in 1 kg", pos="center")
