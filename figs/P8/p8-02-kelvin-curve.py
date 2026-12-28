import math

from _p8 import EDGE, GREY, REPEL, STRUT, dot, page
from _p8_curve import beside, kelvin, under

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

L = kelvin(25)
WANT = {1: 2.86, 2: 1.69, 5: 1.23, 10: 1.11}
assert all(abs(math.exp(L / r) - x) < 0.006 for r, x in WANT.items())


@figure("p8-02-kelvin-curve", size=(FULL, 3.3), kind="graph",
        alt="Relative pressure against the radius from 0.8 to 1000 nanometres in powers of ten. The line for drops falls from 2.86 at 1 "
            "nanometre to 1.11 at 10 and then to 1. The line for hollows rises from 0.35 at 1 nanometre to 0.90 at 10 and then "
            "to 1. A dashed line stands at 1, the flat face.")
def curve(c):
    page(c, FULL, 3.3)
    lo = math.log10(0.8)
    f = ph.Frame(c, (lo, 3), (0, 3.5), box=(1.5, 1.45, 12.9, 7.7))
    f.axes("", "", xticks=[0, 1, 2, 3], xticklabels=[""] * 4, yticks=[0, 1, 2, 3], yticklabels=[""] * 4)
    under(c, f, [0, 1, 2, 3], ["1 nm", "10 nm", "100 nm", "1 µm"], 0)
    beside(c, f, [0, 1, 2, 3], ["0", "1", "2", "3"], lo)
    for sign, ink in ((1, EDGE), (-1, REPEL)):
        run = [lo + (0 - lo) * k / 20 for k in range(21)]
        g = lambda v, sign=sign: min(3.5, math.exp(sign * L / 10 ** v))  # noqa: E731
        f.curve((run, [g(v) for v in run]), color=ink, width=1.6, dash="dashed")
        run = [3 * k / 200 for k in range(201)]
        f.curve((run, [g(v) for v in run]), color=ink, width=2.2)
        for r in (1, 2, 5, 10, 100):
            dot(c, f(math.log10(r), g(math.log10(r))), ink, 0.08)
    c.segment(f(lo, 1), f(3, 1), color=GREY, width=0.9, dash="dashed")
    for r, x in ((1, "2.86"), (2, "1.69"), (5, "1.23"), (10, "1.11")):
        c.text(f(math.log10(r), math.exp(L / r)), x, pos="above right", gap=3)
    for r in (1, 2, 5, 10):
        c.text(f(math.log10(r), math.exp(-L / r)), f"{math.exp(-L / r):.2f}", pos="below right", gap=3)
    c.text(f(1.9, 1.5), STRUT + "drops need more than the pond", color=EDGE)
    c.text(f(1.9, 0.5), STRUT + "hollows need less", color=REPEL)
    c.text(f(3, 1), STRUT + "flat face", pos="above left", gap=3, color=GREY)
    c.text(f(1.5, 0) - (0, 1.0), STRUT + "radius of the face")
    c.text(f(lo, 3.5) + (0, 0.35), STRUT + r"relative pressure $x = p/p_0$", pos="right", gap=0)
