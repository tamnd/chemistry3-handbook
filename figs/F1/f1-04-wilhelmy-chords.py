"""F1, Chapter 4, fig:slo-wilhelmy-chords. Four slopes of the sugar run, each from two readings around its middle."""

from _f1_04 import END, FOUR, SLOPE, SLOPES, SUGAR, T, TURN, turn

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-04-wilhelmy-chords", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="The readings of the angle against the time, with four straight lines through them. The slopes are minus 0.200 degrees "
            "per minute at the start, minus 0.167 at 60 minutes, minus 0.113 at 240 and minus 0.044 at 450. A dashed line "
            "at minus 18.54 degrees is the end of the reaction.")
def wilhelmy_chords(c):
    ph.plot_frame(c, 0, 660, -22, 52, x="t", y=r"\alpha", xunit="min", yunit=r"{}^{\circ}", xticks=(0, 120, 240, 360, 480, 600),
                  yticks=(-20, -10, 0, 10, 20, 30, 40, 50))
    c.points(list(zip(T, TURN, strict=True)), color=SUGAR, r=1.8)
    c.segment((0, END), (650, END), color="muted", width=0.9, dash="dashed")
    c.text((300, END + 0.6), "the end, −18.54°", pos="above", gap=1)
    for (mid, a, b), s in zip(FOUR, SLOPES, strict=True):
        m = (turn(a)[1] + turn(b)[1]) / 2
        half = 62 if mid > 60 else 40
        c.segment((mid - min(half, mid), m - s * min(half, mid)), (mid + half, m + s * half), color=SLOPE, width=1.6)
        c.label((mid + (26 if mid < 100 else 16), m + (3.5 if mid < 100 else 2)), f"{s:.3f}", pos="right", color=SLOPE, gap=2)
