"""P7, Chapter 11, fig:imp-check-double-area. Three half circles in ohm for a question."""

from _p7 import page
from _p7_11 import STRUT, computed, impedance, plane, say, sweep, top, trace

from chb.figlib import FULL, figure

CASES = (("A", 2.5, 12.0), ("B", 5.0, 24.0), ("C", 5.0, 24.0))      # name, liquid and step in ohm
LAYERS = [1 / (2 * 3.141592653589793 * r * nu) for r, nu in ((12.0, 310), (24.0, 310), (24.0, 78))]
assert abs(LAYERS[0] - 2 * LAYERS[1]) < 1e-12 and LAYERS[2] > 3.9 * LAYERS[1]


@figure("p7-11-check-double-area", size=(FULL, 1.85), kind="graph",
        alt="Three half circles in ohm on the same scale. A is 12 ohm wide with its top at 310 hertz. B is 24 ohm wide with its top at 310 hertz. C is 24 ohm wide with its top at 78 hertz.")
def areas(c):
    page(c, FULL, 1.85)
    for k, ((name, rs, r), layer) in enumerate(zip(CASES, LAYERS, strict=True)):
        f = plane(c, 0.75 + 4.45 * k, 1.35, 0.115, (0, 31), (0, 16), (0, 10, 20, 30), (0, 10), of="ohm", words=False)
        names = ("$Z'$, ohm", "$-Z''$, ohm")
        say(c, (f(15.5, 0)[0], 0.75), names[0], pos="center", gap=0)
        say(c, (f(0, 0)[0] - 0.3, 3.55), names[1], gap=0)
        trace(c, f, [impedance(nu, rs, r, layer) for nu in sweep(1e6, 0.03)], width=1.4)
        z = impedance(top(r, layer), rs, r, layer)
        computed(c, f, z)
        say(c, f(z.real, -z.imag), f"{top(r, layer):.0f} Hz", pos="above", gap=4)
        c.text((f(28.5, 0)[0], 3.2), STRUT + r"\textbf{" + name + "}")
