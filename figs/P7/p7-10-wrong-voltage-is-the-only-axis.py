"""P7, Chapter 10, fig:duk-wrong-voltage-is-the-only-axis. One potential, two moments, two different liquids beside the metal."""

from _p7 import STRUT, page
from _p7_10 import draw, duck, moment, names, profile, spot, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck()
AT = (moment(CURVE, N, 50), moment(CURVE, N, 50, True))
XS = [2 * k for k in range(76)]
WARM = "#B45309"


@figure("p7-10-wrong-voltage-is-the-only-axis", size=(FULL, 3.1), kind="graph",
        alt="Left: a duck with two dots, both at 50 millivolts past the middle, one on the way there after 2.5 seconds near the peak, one on the way back after 5.5 seconds near zero. Right: the partner against the distance from the "
            "metal at both moments. Both curves begin at 0.12. After 2.5 seconds it climbs to the full amount within 70 micrometres, after 5.5 seconds it is only at three quarters there.")
def voltage(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (-200, 200), (-200, 250), box=(1.35, 1.25, 6.15, 6.6))
    f.axes("", "", "", "", xticks=(-200, 0, 200), yticks=(-200, -100, 0, 100, 200), over=0.12)
    names(c, f, "potential past the middle, mV", r"µA/cm$^2$", down=0.85, up=0.2)
    zero(c, f)
    c.segment(f(50, -200), f(50, 235), color="muted", width=0.9, dash="dashed")
    draw(c, f, [(x, 1000 * y) for x, y in CURVE], N, heads=(0.42, 0.55))
    for k, words, colour, pos in zip(AT, ("2.5 s", "5.5 s"), ("accent", WARM), (45, 315), strict=True):
        spot(c, f, CURVE[k - 1][0], 1000 * CURVE[k - 1][1], words, pos, 5, r=0.11, colour=colour)
    g = ph.Frame(c, (0, 150), (0, 1.1), box=(7.6, 1.25, 12.8, 6.6))
    g.axes("", "", "", "", xticks=(0, 50, 100, 150), yticks=(0, 0.5, 1), over=0.12)
    names(c, g, "distance from the metal, µm", "partner, part of the full amount", down=0.85, up=0.2)
    for k, colour, dash in zip(AT, ("accent", WARM), ("solid", "dashed"), strict=True):
        ys = [1 - profile(k, 1e-6 * x) for x in XS]
        assert abs(ys[0] - 0.125) < 0.01
        g.curve((XS, ys), color=colour, width=2.3, dash=dash)
    c.text(g(30, 0.86), STRUT + "2.5 s", pos="left", gap=4, color="accent")
    c.text(g(75, 0.72), STRUT + "5.5 s", pos=315, gap=5, color=WARM)
