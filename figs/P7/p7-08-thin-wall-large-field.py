"""P7, Chapter 8, fig:wal-thin-wall-large-field. The potential across 5 nm of wall, and the steepest line that dry air can bear."""

from _p7 import STRUT, page, tint
from _p7_08 import BACK, FAT, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

THICK, DROP, AIR = 5.0, 90.0, 3.0                                              # nm, mV, and 3 million V/m = 3 mV/nm
assert DROP / THICK == 18.0 and DROP / THICK / AIR == 6.0


@figure("p7-08-thin-wall-large-field", size=(FULL, 2.8), kind="graph",
        alt="The potential against the place, from 5 nanometres inside the wall to 10 nanometres outside. It is flat at minus 90 millivolts, rises in a "
            "straight steep line to zero over the 5 nanometres of the wall, and is flat again. A dashed line from the same start, for air, rises by "
            "only 15 millivolts over the wall.")
def field(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (-5, 10), (-100, 20), box=(1.6, 1.25, 12.8, 6.0))
    c.path([f(0, -100), f(THICK, -100), f(THICK, 20), f(0, 20)], closed=True, color=None, fill=tint(FAT, 0.7), layer=BACK)
    f.axes("", "", "", "", xticks=(-5, 0, 5, 10), yticks=(-80, -40, 0), xat=-100, over=0.12)
    names(c, f, "place, nm", "potential, mV", down=0.85, up=0.2)
    c.segment(f(0, -DROP), f(10, -DROP + 10 * AIR), color="ink", width=1.2, dash="dashed")
    c.path([f(-5, -DROP), f(0, -DROP), f(THICK, 0), f(10, 0)], color="accent", width=2.2)
    c.text(f(-2.5, -DROP), STRUT + "inside", pos="above", gap=2)
    c.text(f(7.5, 0), STRUT + "outside", pos="above", gap=2)
    c.text(f(2.5, 10), STRUT + "wall")
    c.text(f(0.2, -20), STRUT + "18 mV", pos="right", gap=0)
    c.text(f(0.2, -30), STRUT + "for each nm", pos="right", gap=0)
    c.text(f(5.4, -84), STRUT + "3 mV for each nm: a spark in air", pos="right", gap=0)
