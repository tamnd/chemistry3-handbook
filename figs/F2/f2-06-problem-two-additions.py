"""F2, Chapter 6, fig:bat-two-additions. The two curves of exr:bat-two-curves, computed with a bath of 5 °C that takes 1 W for each kelvin."""

from _f2_06 import COLD, HOT, flask_temperature, frame

from chb.figlib import FULL, figure

A, B = flask_temperature(30, 1), flask_temperature(30, 10)
MARKS = (0, 10, 20, 30, 35, 40, 50, 60)
TABLE = ((A, (5.0, 8.9, 10.2, 10.5, 8.3, 6.6, 5.4, 5.1)), (B, (5.0, 6.4, 8.2, 9.3, 9.2, 8.5, 7.1, 6.1)))


def at(line, t):
    return min(line, key=lambda p: abs(p[0] - t))[1]


for run, row in TABLE:
    assert [round(at(run, t), 1) for t in MARKS] == list(row)


@figure("f2-06-problem-two-additions", size=(FULL * 0.92, 2.8), kind="graph",
        alt="The two curves of the table. Curve A climbs fast, reaches 10.5 °C at 30 minutes and falls at once when the addition ends. Curve B climbs more slowly to 9.3 °C, "
            "stays nearly flat for some minutes after 30 minutes and falls late.")
def two(c):
    q = frame(c, (0, 60), (4, 12), (0, 10, 20, 30, 40, 50, 60), (4, 6, 8, 10, 12), "minutes", "°C", size=(14.8, 7.4), at=(1.2, 1.4))
    c.segment(q(30, 4), q(30, 12), width=0.8, dash="dashed", color="muted")
    c.text(q(30.6, 11.7), "addition ends", pos="right", gap=0, size="small", color="muted")
    for run, colour, name, p in ((A, HOT, "A", (12, 10.1)), (B, COLD, "B", (44.5, 8.6))):
        c.path([q(t, v) for t, v in run[::50]], color=colour, width=2.0)
        for t in MARKS:
            c.circle(q(t, at(run, t)), 0.1, fill=colour, color=None)
        c.text(q(*p), name, gap=0, color=colour)
