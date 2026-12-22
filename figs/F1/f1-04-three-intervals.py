"""F1, Chapter 4, fig:slo-three-intervals. One run of 1850 and three intervals: three slopes, and none of them is wrong."""

from _f1_04 import OTHER, SLOPE, SUGAR, T, THIRD, TURN, chord, turn

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-04-three-intervals", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="The angle of the light against the time for all readings of one day, from 47 degrees down to minus 10 degrees. "
            "Three straight lines join two readings each: from 15 to 60 minutes the slope is minus 0.178 degrees per "
            "minute, from 60 to 240 minutes minus 0.135, and from 15 to 630 minutes minus 0.087.")
def three_intervals(c):
    ph.Frame(c, (0, 660), (-15, 50)).axes("t", r"\alpha", "min", r"{}^{\circ}", xticks=(120, 240, 360, 480, 600),
                                          yticks=(-10, 0, 10, 20, 30, 40, 50), xat=0, over=(30, 4))
    c.points(list(zip(T, TURN, strict=True)), color=SUGAR, r=1.8)
    for a, b, want, colour, at, pos, dash in (
            (15, 630, -0.087, THIRD, (375, 17), "above right", "dashed"),
            (60, 240, -0.135, OTHER, (205, 7), "left", "solid"),
            (15, 60, -0.178, SLOPE, (60, 42), "right", "solid")):
        p, q = turn(a), turn(b)
        assert round(chord(p, q), 3) == want
        c.segment(p, q, color=colour, width=1.6, dash=dash)
        c.label(at, rf"{want:.3f}\,{{}}^{{\circ}}/\mathrm{{min}}", pos=pos, color=colour)
