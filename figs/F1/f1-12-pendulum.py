"""F1, Chapter 12, fig:apx-pendulum. A pendulum with a small and a large swing, and the error of the angle in place of its sine."""

import math

from _f1_12 import EXACT, MORE, SHORT

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def error(deg):
    t = math.radians(deg)
    return 100 * (t / math.sin(t) - 1) if deg else 0.0


def guess(deg):
    return 100 * math.radians(deg) ** 2 / 6


assert (round(error(10), 1), round(error(30), 1), round(guess(10), 1), round(guess(30), 1)) == (0.5, 4.7, 0.5, 4.6)


@figure("f1-12-pendulum", size=(FULL, 2.7), kind="apparatus",
        alt="On the left a pendulum hangs from a ceiling, drawn at 10 degrees and at 45 degrees from an upright dashed line. On the right a graph: the angle is "
            "larger than its sine by 0.5 percent at 10 degrees, by 4.7 percent at 30 degrees and by 11 percent at 45 degrees. A dashed curve, the "
            "estimate, runs a little below.")
def pendulum(c):
    top, long = (3.4, 7.4), 6.6
    ph.ceiling(c, 1.2, 5.6, 7.4)
    c.segment(top, (3.4, 0.1), color="muted", width=0.9, dash="dashed")
    for deg, col in ((10, EXACT), (45, SHORT)):
        t = math.radians(deg)
        end = (top[0] + long * math.sin(t), top[1] - long * math.cos(t))
        c.segment(top, end, color=col, width=1.2)
        c.circle(end, 0.42, fill=tint(col, 0.35), color=col, width=1.1)
        r = 4.6 if deg == 10 else 2.6
        c.arc(top, r, -90, -90 + deg, color=col, width=1.0)
    c.label((3.4 + 4.95 * math.sin(math.radians(20)), 7.4 - 4.95 * math.cos(math.radians(20))), r"10^\circ", pos="center", color=EXACT)
    c.label((3.4 + 3.3 * math.sin(math.radians(27)), 7.4 - 3.3 * math.cos(math.radians(27))), r"45^\circ", pos="center", color=SHORT)
    c.text((0, 8.7), "(a)", pos="right", gap=0)
    f = ph.Frame(c, (0, 48), (0, 12), box=(12.4, 0, 20.6, 7.4))
    f.axes(r"\theta", "", r"^\circ", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 2, 4, 6, 8, 10, 12), over=0.3)
    c.curve(f.fn(error, 0, 46), color=SHORT, width=1.7)
    c.curve(f.fn(guess, 0, 48), color=MORE, width=1.2, dash="dashed")
    c.points([f(10, error(10)), f(30, error(30))], color=SHORT, r=2.8)
    c.label(f(10, error(10)), r"0.5\,\%", pos="above", gap=5, color=SHORT)
    c.label(f(30, error(30)), r"4.7\,\%", pos="above left", gap=4, color=SHORT)
    c.text((12.6, 8.7), "(b) error in percent", pos="right", gap=0)
