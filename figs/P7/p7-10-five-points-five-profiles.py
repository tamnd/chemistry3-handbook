"""P7, Chapter 10, fig:duk-five-points-five-profiles. Five places on the curve and the partner beside the metal at each."""

from _p7 import STRUT, page
from _p7_10 import MARK, C, D, F, draw, duck, moment, names, profile, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck()
AT = [moment(CURVE, N, -50), moment(CURVE, N, 28.5), N, moment(CURVE, N, 42, True), moment(CURVE, N, -29.7, True)]
XS = [1.5 * k for k in range(68)]
NEAR = [[1 - profile(k, 1e-6 * x) for x in XS] for k in AT]
SLOPE = [CURVE[min(k, len(CURVE)) - 1][1] * 10 / (F * D * C) * 1e-6 for k in AT]             # part of the full amount in one micrometre
assert [round(p[0], 2) for p in NEAR] == [0.87, 0.25, 0.0, 0.16, 0.76], [round(p[0], 2) for p in NEAR]


@figure("p7-10-five-points-five-profiles", size=(FULL, 3.6), kind="graph",
        alt="Above, a duck with five numbered points: 1 on the climb, 2 at the peak, 3 at the turn, 4 where the way back crosses zero, 5 at the second peak. Below, five small graphs of the partner against the distance "
            "from 0 to 100 micrometres, with a dashed tangent at the metal. 1: almost full. 2: a quarter at the metal, a short hollow. 3: empty at the metal, a long hollow. 4: flat at the metal, still low. "
            "5: three quarters at the metal, and lower farther out.")
def five(c):
    page(c, FULL, 3.6)
    f = ph.Frame(c, (-200, 200), (-230, 250), box=(3.2, 4.75, 11.2, 8.25))
    f.axes("", "", "", "", xticks=(-200, -100, 0, 100, 200), yticks=(-100, 0, 100, 200), over=0.12)
    names(c, f, "potential past the middle, mV", r"µA/cm$^2$", down=0.8, up=0.1)
    zero(c, f)
    draw(c, f, [(x, 1000 * y) for x, y in CURVE], N, heads=(0.24, 0.24))
    for k, (i, pos) in enumerate(zip(AT, ("left", "above", "right", "below", "below"), strict=True), 1):
        p = f(CURVE[i - 1][0], 1000 * CURVE[i - 1][1])
        c.circle(p, 0.08, color="ink", width=0.5, fill="ink", layer=MARK)
        c.text(p, f"{k}", pos=pos, gap=4)
        x0 = 0.75 + 2.52 * (k - 1)
        g = ph.Frame(c, (0, 100), (0, 1.08), box=(x0, 1.15, x0 + 2.05, 3.0))
        g.axes("", "", "", "", xticks=(0, 50, 100), yticks=(0, 1), over=0.05, yticklabels=None if k == 1 else ["", ""])
        c.segment(g(0, 1), g(100, 1), color="muted", width=0.7, dash="dotted")
        near, slope = NEAR[k - 1], SLOPE[k - 1]
        far = min(100, (1 - near[0]) / slope if slope > 1e-4 else near[0] / -slope if slope < -1e-3 else 60)
        c.segment(g(0, near[0]), g(far, near[0] + slope * far), color="ink", width=1.2, dash="dashed")
        g.curve((XS, near), color="accent", width=2.0)
        c.text(g(50, 1.12), rf"\textbf{{{k}}}", pos="above", gap=3)
    c.text((6.7, 0.3), STRUT + "distance from the metal, µm")
    c.text((0.3, 3.55), STRUT + "partner", pos="right", gap=0)
