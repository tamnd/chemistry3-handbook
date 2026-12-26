"""P7, Chapter 10, fig:duk-check-what-is-near. Four places and four pictures, for question 1. The answers are in solutions.md."""

from _p7 import STRUT, page
from _p7_10 import MARK, draw, duck, moment, names, profile, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck()
AT = {"a": moment(CURVE, N, -100), "b": moment(CURVE, N, 28.5), "c": N, "d": moment(CURVE, N, 0, True)}
XS = [1.5 * k for k in range(68)]


@figure("p7-10-check-what-is-near", size=(FULL, 3.2), kind="graph",
        alt="Left, a duck with four places: a on the flat part before the climb, b at the first peak, c at the turn, d on the way back at zero millivolts. Right, four small graphs of the partner against the distance from 0 to "
            "100 micrometres. 1: zero at the metal, a long slow climb. 2: almost full everywhere. 3: a half at the metal, lower at 18 micrometres, then a climb. 4: a quarter at the metal and a short climb.")
def near(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (-200, 200), (-200, 250), box=(1.35, 1.25, 6.0, 6.9))
    f.axes("", "", "", "", xticks=(-200, 0, 200), yticks=(-200, -100, 0, 100, 200), over=0.12)
    names(c, f, "potential past the middle, mV", r"µA/cm$^2$", down=0.85, up=0.2)
    zero(c, f)
    draw(c, f, [(x, 1000 * y) for x, y in CURVE], N, heads=(0.33, 0.62))
    for name, pos in (("a", "above"), ("b", "above"), ("c", "right"), ("d", "right")):
        x, y = CURVE[AT[name] - 1]
        c.circle(f(x, 1000 * y), 0.09, color="ink", width=0.5, fill="ink", layer=MARK)
        c.text(f(x, 1000 * y), f"${name}$", pos=pos, gap=5)
    for k, name in enumerate("cadb"):
        x0, y0 = 7.5 + 2.95 * (k % 2), 4.75 - 3.5 * (k // 2)
        g = ph.Frame(c, (0, 100), (0, 1.08), box=(x0, y0, x0 + 2.35, y0 + 2.15))
        g.axes("", "", "", "", xticks=(0, 50, 100), yticks=(0, 1), over=0.05)
        c.segment(g(0, 1), g(100, 1), color="muted", width=0.7, dash="dotted")
        g.curve((XS, [1 - profile(AT[name], 1e-6 * x) for x in XS]), color="accent", width=2.1)
        c.text(g(50, 1.1), rf"\textbf{{{k + 1}}}", pos="above", gap=3)
    c.text((10.2, 0.4), STRUT + "distance from the metal, µm")
