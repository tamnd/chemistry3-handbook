"""B2, Chapter 11, fig:mtc-problem-curves. The oxygen in two tubes, invented."""

from _b2_11 import ELECTRON, LABEL, Plot, note, page, say
from chb.figlib import FULL, figure

H = 3.2


@figure("b2-11-problem-curves-of-oxygen", size=(FULL, H), kind="graph",
        alt="A graph of oxygen in micromoles per litre from 0 to 250 against time from 0 to 6 minutes. Curve A goes from 240 slowly to 230 at 2 "
            "minutes, then steeply to 170 at 4 minutes, and then slowly to 160 at 6 minutes. Curve B is one straight line from 240 to 48. An arrow "
            "at 2 minutes says that ADP is added.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.6, 1.4, 12.2, 7.1), (0, 6), (0, 250))
    p.axes(range(7), range(0, 251, 50), "time, min", "oxygen, µmol/L", grid=True)
    p.points((0, 2, 4, 6), (240, 230, 170, 160), ELECTRON, 2.0)
    p.points((0, 6), (240, 48), LABEL, 2.0, "dashed")
    say(c, p.u(6) + 0.2, p.v(160), r"\textbf{A}", "right", ELECTRON)
    say(c, p.u(6) + 0.2, p.v(48), r"\textbf{B}", "right", LABEL)
    p.upright(2)
    say(c, p.u(2) + 0.15, p.v(20), "ADP is added", "right")
    note(c, 13.3, 7.45)
