"""P7, Chapter 4, fig:lay-where-is-the-dip. One dip on two rulers."""

from _p7 import STRUT, page
from _p7_04 import SHIFT, ZERO, capacitance

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert round(ZERO - SHIFT, 2) == 0.29


@figure("p7-04-where-is-the-dip", size=(FULL, 3.0), kind="graph",
        alt="The dip of the platinum face with 0.1 millimoles of added salt between two rulers. On the lower ruler, hydrogen in the same acid, the lowest place is at 0.53 volts. On the "
            "upper ruler, the standard hydrogen electrode, it is at 0.29. At the left stand minus signs, at the right plus signs.")
def rulers(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0.44, 0.62), (48, 130), box=(1.0, 1.35, 12.4, 5.9))
    pts = [(e, v) for e, v in capacitance("sodium", "0.1") if 0.4399 < e < 0.6201 and v <= 126]
    f.curve(([e for e, _ in pts], [v for _, v in pts]), width=1.8)
    for y, ticks, off, way in ((1.35, (0.45, 0.5, 0.55, 0.6), 0.0, -1), (5.9, (0.25, 0.3, 0.35), SHIFT, 1)):
        c.segment((1.0, y), (12.4, y), width=1.0)
        for t in ticks:
            x = f(t + off, 48)[0]
            c.segment((x, y - 0.1), (x, y + 0.1), width=0.9)
            c.text((x, y + 0.36 * way), STRUT + f"{t:.2f}")
    x = f(ZERO, 48)[0]
    c.segment((x, 1.35), (x, 5.9), width=0.9, dash="dashed")
    c.text((6.7, 0.45), STRUT + "volts against hydrogen in the same acid")
    c.text((6.7, 6.85), STRUT + "volts against the standard hydrogen electrode")
    for xx in (3.6, 4.15, 4.7):
        c.segment((xx - 0.12, 5.2), (xx + 0.12, 5.2), width=1.4)
    for xx in (8.4, 8.95, 9.5):
        c.segment((xx - 0.12, 5.2), (xx + 0.12, 5.2), width=1.4)
        c.segment((xx, 5.08), (xx, 5.32), width=1.4)
    c.text((4.15, 4.75), STRUT + "metal negative")
    c.text((8.95, 4.75), STRUT + "metal positive")
    c.text((x + 0.1, 3.5), STRUT + "no charge", pos="right", gap=1)
