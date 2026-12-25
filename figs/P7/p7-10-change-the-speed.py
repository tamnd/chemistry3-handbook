"""P7, Chapter 10, fig:duk-change-the-speed. One curve for one speed and one concentration. The moving figure is p7-change-the-speed."""

from _p7 import STRUT, page
from _p7_10 import draw, duck, names, spot, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck(0.4)


@figure("p7-10-change-the-speed", size=(FULL, 3.1), kind="graph",
        alt="A duck for 0.4 volt in a second and 1 millimole in a litre. Its first peak is 0.45 milliamperes for each square centimetre high and stands on a dashed line at 28.5 millivolts past the middle. The second peak stands "
            "on a dashed line at minus 30 millivolts.")
def change(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (-200, 200), (-0.6, 0.9), box=(1.5, 1.25, 12.6, 6.7))
    f.axes("", "", "", "", xticks=(-200, -100, 0, 100, 200), yticks=(-0.4, 0, 0.4, 0.8), over=0.12)
    names(c, f, "potential past the middle, mV", r"current density, mA/cm$^2$", down=0.85, up=0.2)
    zero(c, f)
    for x in (28.5, -29.7):
        c.segment(f(x, -0.6), f(x, 0.85), color="muted", width=0.9, dash="dashed")
    draw(c, f, CURVE, N)
    spot(c, f, 28.5, max(p[1] for p in CURVE))
    spot(c, f, -29.7, min(p[1] for p in CURVE))
    c.text(f(60, 0.76), STRUT + "0.4 V/s and 1 mmol/L", pos="right", gap=0)
    c.text(f(28.5, -0.5), STRUT + "28.5 mV", pos="right", gap=4)
    c.text(f(-29.7, 0.6), STRUT + r"$-$30 mV", pos="left", gap=4)
