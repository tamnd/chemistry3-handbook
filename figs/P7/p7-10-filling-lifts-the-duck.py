"""P7, Chapter 10, fig:duk-filling-lifts-the-duck. The filling current of the double layer under a large and under a small duck."""

from _p7 import page
from _p7_10 import CAPACITY, draw, duck, names, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FILL = 0.1 * CAPACITY * 5                           # mA/cm^2 at 5 V/s
assert abs(FILL - 0.10) < 1e-9


@figure("p7-10-filling-lifts-the-duck", size=(FULL, 3.1), kind="graph",
        alt="Two graphs of the current density in milliamperes for each square centimetre. Left, 1 millimole in a litre: the solid and the dashed duck nearly agree, with a peak near 1.6. Right, a tenth of it: the dashed duck has a "
            "peak of 0.16; the solid one lies 0.1 higher on the way there and 0.1 lower on the way back, so that it is a wide open mouth.")
def filling(c):
    page(c, FULL, 3.1)
    for x0, part, top, ticks, title in ((1.35, 1, 2, (-1, 0, 1, 2), "1 mmol/L"), (7.8, 0.1, 0.3, (-0.2, -0.1, 0, 0.1, 0.2, 0.3), "0.1 mmol/L")):
        f = ph.Frame(c, (-200, 200), (-1.5 if part == 1 else -0.25, top), box=(x0, 1.25, x0 + 4.8, 6.2))
        f.axes("", "", "", "", xticks=(-200, 0, 200), yticks=ticks, over=0.12)
        names(c, f, "potential past the middle, mV", r"mA/cm$^2$", down=0.85, up=0.2)
        c.text((x0 + 3.2, 6.65), r"\strut\textbf{" + title + "}")
        zero(c, f)
        curve, n = duck(5)
        curve = [(x, part * y) for x, y in curve]
        full = [(x, y + (FILL if k < n else -FILL)) for k, (x, y) in enumerate(curve)]
        draw(c, f, full, n, width=2.2, heads=(0.4, 0.45))
        draw(c, f, curve, n, colour="ink", width=1.4, dash="dashed", heads=(0, 0))
