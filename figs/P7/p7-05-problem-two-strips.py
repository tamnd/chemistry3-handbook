"""P7, Chapter 5, fig:nst-problem-two-strips. A cell with two silver strips for a problem."""

from _p7 import STRUT, liquid, meter, page, plate, vessel

from chb.figlib import MARK, figure
from chb.figlib import physics as ph

W = 4.24


@figure("p7-05-problem-two-strips", size=(W, 2.7), kind="apparatus",
        alt="Two glasses with a bridge between them, and a silver strip in each. The left glass has silver nitrate. The right glass has potassium iodide, and its strip has a coat of silver "
            "iodide. Wires go to a meter that shows -709 millivolts.")
def strips(c):
    page(c, W, 2.7)
    for x, words in ((1.0, "silver nitrate"), (6.5, "potassium iodide")):
        liquid(c, x, 1.35, x + 3.2, 3.5)
        vessel(c, x, 1.35, x + 3.2, 4.2)
        c.text((x + 1.6, 0.95), STRUT + words)
        c.text((x + 1.6, 0.5), STRUT + "0.010 mol/kg")
    plate(c, 1.45, 1.7, 1.75, 5.0, "#A7AFB8")
    c.path([(8.88, 1.62), (9.32, 1.62), (9.32, 3.7), (8.88, 3.7)], closed=True, width=0.7, fill="#EBD98A")
    plate(c, 8.95, 1.7, 9.25, 5.0, "#A7AFB8")
    c.path([(3.4, 2.3), (3.4, 4.9), (7.3, 4.9), (7.3, 2.3)], width=7.0, color="ink")
    c.path([(3.4, 2.3), (3.4, 4.9), (7.3, 4.9), (7.3, 2.3)], width=5.0, color="#D7E6F3", layer=MARK)
    c.text((5.35, 4.65), STRUT + "bridge", pos="below", gap=2)
    ph.wire(c, [(1.6, 5.0), (1.6, 6.1), (9.1, 6.1), (9.1, 5.0)])
    meter(c, 5.35, 6.1, r=0.4)
    c.text((5.85, 6.1), STRUT + "−709 mV", pos="above right", gap=2)
    c.text((8.85, 2.4), STRUT + "coat", pos="left", gap=1)
