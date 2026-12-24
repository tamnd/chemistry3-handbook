"""P7, Chapter 4, fig:lay-energy-of-both. The voltage while 100 C run out: a cell and a capacitor."""

from _p7 import STRUT, page, tint
from _p7_04 import names

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

VOLTS, CHARGE = 1.5, 100.0
assert VOLTS * CHARGE == 150 and VOLTS * CHARGE / 2 == 75


@figure("p7-04-energy-of-both", size=(FULL, 2.3), kind="graph",
        alt="Two graphs of the voltage against the charge that has left, from 0 to 100 coulombs. The ideal cell stays at 1.5 volts, and the area under it is 150 joules. The "
            "capacitor falls in a straight line from 1.5 volts to 0, and the area under it is 75 joules.")
def both_ways(c):
    page(c, FULL, 2.3)
    for x0, words, end, joule in ((1.2, "a cell", VOLTS, 150), (7.8, "a capacitor", 0.0, 75)):
        f = ph.Frame(c, (0, 110), (0, 1.8), box=(x0, 1.25, x0 + 5.2, 4.6))
        c.path([f(0, 0), f(100, 0), f(100, end), f(0, VOLTS)], closed=True, color=None, fill=tint("#8A9099", 0.72), layer=BACK)
        f.axes("", "", "", "", xticks=(0, 50, 100), yticks=(0, 0.5, 1, 1.5), over=0.15)
        names(c, f, "charge that has left, C", "volts", up=0.3)
        f.curve(([0, 100], [VOLTS, end]), width=1.8)
        c.text((x0 + 3.0, 5.15), STRUT + words)
        c.text(f(50 if end else 32, 0.7 if end else 0.45), STRUT + f"{joule} J")
