"""P3, Chapter 1, fig:zer-problem-body-in-a-room. Three made-up readings of a pan of soup."""

from _p3 import STRUT

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

READINGS = ((0, 80.0), (10, 56.0), (20, 41.6))
assert abs((56 - 20) / (80 - 20) - (41.6 - 20) / (56 - 20)) < 1e-9


@figure("p3-01-problem-body-in-a-room", size=(WIDE, 2.6), kind="graph", aspect="auto",
        alt="Temperature against time. Three points: 80 degrees Celsius at the start, 56 after 10 minutes and 41.6 after 20 minutes. The axis goes on to 40 minutes, and the temperature of the room is not shown.")
def soup(c):
    ph.plot_frame(c, 0, 40, 0, 90, x="t", xunit="min", y=r"\text{soup}", yunit="°C", xticks=(0, 10, 20, 30, 40), yticks=(0, 20, 40, 60, 80))
    c.points(READINGS, color="accent", r=2.8)
    for t, y in READINGS:
        c.text((t + 1, y + 1.5), STRUT + f"{y:g} °C", pos="above right", gap=0)
    c.text((30, 30), STRUT + "?")
