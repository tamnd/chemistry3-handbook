import math

from _p8 import ATTRACT, EDGE, GREY, REPEL, STRUT, dot, page
from _p8_curve import KB, NA, kelvin, molar, tension

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

T = 20
KT = KB * (T + 273.15)
G, V = tension(T), molar(T) / NA
edge = lambda r: 4 * math.pi * (r * 1e-9) ** 2 * G / KT  # noqa: E731
gain = lambda r, x=4: 4 / 3 * math.pi * (r * 1e-9) ** 3 / V * math.log(x)  # noqa: E731
TOP = kelvin(T) / math.log(4)
assert f"{TOP:.2f}" == "0.78" and round(edge(TOP) - gain(TOP)) in (45, 46)


@figure("p8-02-hill-of-a-drop", size=(FULL, 3.1), kind="graph",
        alt="Energy in units of kT against the radius of the drop from 0 to 1.6 nanometres. A blue line for the edge rises, an "
            "orange line for the inside falls. Their sum rises to a hill of 45 kT at 0.78 nanometres, comes back to zero at 1.17 and "
            "then falls.")
def hill(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 1.7), (-250, 250), box=(1.6, 0.4, 12.4, 7.1))
    c.arrow(f(0, -250), f(0, 262), color="ink", width=0.9)
    c.arrow(f(0, 0), f(1.75, 0), color="ink", width=0.9)
    for v in (-200, -100, 0, 100, 200):
        c.segment(f(0, v) - (0.08, 0), f(0, v) + (0.08, 0), color="ink", width=0.8)
        c.text(f(0, v), str(v).replace("-", "−"), pos="left", gap=6)
    for v in (1.0, 1.5):
        c.segment(f(v, 0) - (0, 0.08), f(v, 0) + (0, 0.08), color="ink", width=0.8)
        c.text(f(v, 0), f"{v}", pos="below", gap=5)
    for g, ink, width, end in ((edge, ATTRACT, 1.4, math.sqrt(250 / edge(1))), (lambda r: -gain(r), REPEL, 1.4, (250 / gain(1)) ** (1 / 3)),
                               (lambda r: edge(r) - gain(r), EDGE, 3.0, 1.66)):
        run = [end * k / 200 for k in range(201)]
        run = [r for r in run if -250 <= g(r) <= 250]
        f.curve((run, [g(r) for r in run]), color=ink, width=width)
    p = f(TOP, edge(TOP) - gain(TOP))
    c.segment(f(TOP, 0), p, color=GREY, width=0.9, dash="dashed")
    dot(c, p, "ink", 0.1)
    c.text(p, "$\\Delta G^*$", pos="above", gap=4)
    c.text(f(TOP, 0), "$r^*$", pos="below", gap=5)
    c.text(f(0.62, 200), STRUT + r"the edge, $4\pi r^2\gamma$", color=ATTRACT, pos="left", gap=0)
    c.text(f(0.62, -190), STRUT + "the inside", color=REPEL, pos="left", gap=0)
    c.text(f(1.5, -78), STRUT + "the sum", color=EDGE, pos="right", gap=0)
    c.text(f(1.7, 0) + (0, 0.32), STRUT + "radius, nm")
    c.text(f(0, 262) + (0.1, 0.1), STRUT + "Gibbs energy, $kT$", pos="right", gap=0)
