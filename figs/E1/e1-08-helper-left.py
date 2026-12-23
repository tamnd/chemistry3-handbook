"""E1, Chapter 8, fig:lau-helper. The part of the helper TAED that is left, measured after 5, 10 and 20 minutes, and a half-life of 3 minutes."""

from _e1_08 import JOBS

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

POINTS = ((0, 100), (5, 32), (10, 7), (20, 1.4))           # HERA report on TAED: 23 °C, pH 10, with perborate


def left(t):
    return 100 * 0.5 ** (t / 3)


assert all(abs(left(t) - p) < 3.2 for t, p in POINTS) and [round(left(t), 1) for t in (3, 6, 9)] == [50, 25, 12.5]


@figure("e1-08-helper-left", size=(FULL, 2.2), kind="graph",
        alt="A curve that falls by half every 3 minutes from 100 percent: 50, 25 and 12.5 percent after 3, 6 and 9 minutes. Measured points lie on it or near it: "
            "32 percent after 5, 7 after 10 and 1.4 after 20 minutes.")
def helper(c):
    colour = JOBS[4][1]
    f = ph.Frame(c, (0, 21.5), (0, 108), box=(0, 0, 11.4, 4.3))
    f.axes(None, None, xticks=[0, 3, 6, 9, 12, 15, 18, 21], yticks=[0, 25, 50, 75, 100])
    c.curve(f.fn(left), color=colour, width=1.7)
    for t in (3, 6, 9):
        c.path([f(0, left(t)), f(t, left(t)), f(t, 0)], color="muted", width=0.8, dash="dashed")
    c.points([f(*p) for p in POINTS], color=colour, r=3)
    for (t, p), dx in zip(POINTS[1:], (0.3, 0.3, -0.4), strict=True):
        c.text(f(t + dx, p + 4), f"{p}\\%", pos=45, gap=2, halo=True)
    c.text((5.7, -0.9), "minutes")
    c.text((0.1, 4.6), "helper that is left, in \\%", pos="right", gap=0)
    c.view(-0.9, 12.55, -1.1, 4.85)
