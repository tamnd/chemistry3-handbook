"""F1, Chapter 6, fig:var-loop. Out on way B and back on way A: the state returns, and an area is left."""

from _f1_06 import HOLD_P, HOLD_T, HOLD_V, p
from _f1_06b import END, P1, START, TB, WORK

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph

AREA = "#2F6E3F"


@figure("f1-06-loop", size=(WIDE, 2.5), kind="graph",
        alt="The pressure against the volume. An arrow goes from the start at 10 litres and 2.48 bar to the right, then down to 1.24 bar at "
            "20 litres, and then back along a curve to the start. The field inside the loop is green, 761 joules.")
def loop(c):
    f = ph.Frame(c, (5, 25), (0, 3), box=(0, 0, 9.4, 5.2))
    back = [(v, p(TB, v)) for v in [20 - 0.2 * k for k in range(51)]]
    c.polygon([f(10, P1), f(20, P1), *(f(*q) for q in back)], fill=tint(AREA, 0.65), color="none", width=0)
    f.axes("", "", "", "", xticks=(5, 10, 15, 20, 25), yticks=(0, 1, 2, 3), over=0.3)
    c.segment(f(10, P1), f(20, P1), color=HOLD_P, width=2.0)
    c.arrow(f(14.5, P1), f(15.4, P1), color=HOLD_P, width=2.0)
    c.segment(f(20, P1), f(20, p(*END)), color=HOLD_V, width=2.0)
    c.arrow(f(20, 1.95), f(20, 1.80), color=HOLD_V, width=2.0)
    c.curve([f(*q) for q in back], color=HOLD_T, width=2.0)
    c.arrow(f(*back[27]), f(*back[31]), color=HOLD_T, width=2.0)
    for q in (START, END):
        c.point(f(q[1], p(*q)), r=2.8)
    c.text(f(10, P1), "start", pos="left", gap=4, halo=True)
    c.text(f(17.2, 2.08), f"{WORK['B'] - WORK['A']:.0f} J", pos="center", color=AREA)
    c.text(f(15, P1), "out: the gas gives 2479 J", pos="above", color=HOLD_P, gap=4)
    c.text(f(13.6, 0.7), "back: it takes 1718 J", pos="center", color=HOLD_T)
    c.text((0.1, 5.8), "pressure (bar)", pos="right", gap=0)
    c.text((9.4, -1.25), "volume (L)", pos="left", gap=0)


assert round(WORK["B"]) == 2479 and round(WORK["A"]) == 1718
