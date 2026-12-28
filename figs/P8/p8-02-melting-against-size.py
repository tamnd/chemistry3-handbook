from _p8 import EDGE, GREY, REPEL, STRUT, dot, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

# Jähnert et al. 2008: width of the holes in nm and melting point of the ice in K
DATA = [(3.03, 215.0), (3.43, 224.9), (3.91, 233.3), (4.43, 239.7)]
T0, C, LAYER = 273.15, 2 * 0.0317 * 1.802e-5 * 273.15 / 6010 * 1e9, 0.60
assert f"{C:.1f}" == "51.9"
assert max(abs(T0 - C / (w / 2 - LAYER) - t) for w, t in DATA) < 2.3


@figure("p8-02-melting-against-size", size=(FULL, 3.2), kind="graph",
        alt="Melting point in kelvin against the radius of the hole from 1.2 to 6 nanometres. Four measured points: 215.0 at 1.52, "
            "224.9 at 1.72, 233.3 at 1.96 and 239.7 at 2.22. The dashed line without a layer lies 10 to 20 kelvin too high, the thick line with a layer goes "
            "near the points. Both come up to the line at 273 K of a large piece.")
def melting(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (1.0, 6.1), (200, 282), box=(1.6, 1.35, 12.6, 7.4))
    f.axes("", "", xticks=range(1, 7), yticks=[200, 220, 240, 260, 280], grid=True)
    c.segment(f(1, T0), f(6.1, T0), color=GREY, width=1.0, dash="dotted")
    for layer, ink, width, dash in ((0, GREY, 1.6, "dashed"), (LAYER, EDGE, 2.6, None)):
        run = [1.0 + 5.0 * k / 200 for k in range(201)]
        run = [r for r in run if r > layer + 0.1 and T0 - C / (r - layer) > 201]
        f.curve((run, [T0 - C / (r - layer) for r in run]), color=ink, width=width, dash=dash)
    for w, t in DATA:
        dot(c, f(w / 2, t), REPEL, 0.13)
    c.text(f(6.1, T0), STRUT + "a large piece, 273 K", pos="above left", gap=3, color=GREY)
    c.text(f(3.3, 246), STRUT + "with a layer of 0.60 nm that stays liquid", pos="right", gap=0, color=EDGE)
    c.text(f(3.3, 238), STRUT + "without a layer: dashed line", pos="right", gap=0, color=GREY)
    c.text(f(3.3, 230), STRUT + "measured: points", pos="right", gap=0, color=REPEL)
    c.text(f(3.5, 200) - (0, 0.95), STRUT + "radius of the hole, nm")
    c.text(f(1, 282) + (0, 0.35), STRUT + "melting point, K", pos="right", gap=0)
