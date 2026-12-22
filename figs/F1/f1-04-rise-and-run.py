"""F1, Chapter 4, fig:slo-rise-and-run. The first readings of 1850 with the triangle of the slope and its two units."""

from _f1_04 import SLOPE, SUGAR, T, TURN, chord, turn

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-04-rise-and-run", size=(WIDE, 2.55), aspect="auto", kind="graph",
        alt="The angle of the light against the time for the first five readings after the mixing. A straight line joins "
            "the readings at 15 and at 60 minutes. Under it a triangle has a level side of 45 minutes and an upright side "
            "that goes down by 8.00 degrees.")
def rise_and_run(c):
    ph.plot_frame(c, 0, 90, 30, 48, x="t", y=r"\alpha", xunit="min", yunit=r"{}^{\circ}", xticks=(0, 15, 30, 45, 60, 75, 90),
                  yticks=(30, 35, 40, 45))
    p, q = turn(15), turn(60)
    slope = chord(p, q)
    assert q[1] - p[1] == -8.0 and round(slope, 3) == -0.178
    c.path([p, (p[0], q[1]), q], color="muted", width=0.7, dash="dashed")
    c.segment(p, q, color=SLOPE, width=1.5)
    c.points([(a, b) for a, b in zip(T, TURN, strict=True) if 0 < a <= 90], color=SUGAR, r=2.2)
    c.label((p[0], (p[1] + q[1]) / 2), r"-8.00^{\circ}", pos="left", gap=4)
    c.label(((p[0] + q[0]) / 2, q[1]), r"45\,\mathrm{min}", pos="below", gap=4)
    c.label((40, 39.9), r"-0.178\,{}^{\circ}/\mathrm{min}", pos="above right", color=SLOPE, gap=3)
