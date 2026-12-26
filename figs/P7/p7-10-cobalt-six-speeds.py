"""P7, Chapter 10, fig:duk-cobalt-six-speeds. Six measured voltammograms of a cobalt porphyrin."""

from _p7 import STRUT, page
from _p7_10 import COBALT, cobalt, cobalt_peaks, draw, names, spot, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p7-10-cobalt-six-speeds", size=(FULL, 3.5), kind="graph",
        alt="Six measured curves, the current in microamperes against the potential from minus 1.6 to minus 0.95 volt. Each starts at the right near zero, goes to the left and dips to a first peak near minus 1.32 volt: from minus 18 "
            "at 0.2 to minus 57 at 2 volts in a second. On the way back each climbs to a second peak near minus 1.24 volt, from 12 to 40 microamperes.")
def six(c):
    page(c, FULL, 3.5)
    f = ph.Frame(c, (-1.6, -0.95), (-72, 50), box=(1.5, 1.25, 12.6, 7.8))
    f.axes("", "", "", "", xticks=(-1.6, -1.5, -1.4, -1.3, -1.2, -1.1, -1), yticks=(-60, -40, -20, 0, 20, 40), over=0.12)
    names(c, f, "potential against ferrocene, V", "current, µA", down=0.85, up=0.2)
    zero(c, f)
    tops = cobalt_peaks()
    for v in COBALT:
        curve = cobalt(v)
        draw(c, f, curve, len(curve) // 2, width=1.5, heads=(0, 0) if v != "2" else (0.36, 0.4))
        a, b, p, q = tops[v]
        spot(c, f, a, b, r=0.06)
        spot(c, f, p, q, r=0.06)
    c.text(f(-1.333, -57.3), STRUT + "2.0 V/s", pos=225, gap=4)
    c.text(f(-1.312, -17), STRUT + "0.20 V/s", pos="above", gap=3)
    c.text(f(-1.12, -40), STRUT + "from the inside out:", pos="right", gap=0)
    c.text(f(-1.12, -47), STRUT + "0.20, 0.32, 0.50,", pos="right", gap=0)
    c.text(f(-1.12, -54), STRUT + "0.80, 1.26, 2.0 V/s", pos="right", gap=0)
    c.text(f(-0.985, -3), STRUT + "start", pos="below", gap=6)
