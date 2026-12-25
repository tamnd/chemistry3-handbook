"""O3, Chapter 5, fig:hid-intercept. A line with an intercept: a second way that does not need B."""

from _o3 import GREY, IN, OUT, STRUT, tint
from _o3_05 import UNDER, graph, model, page

from chb.figlib import FULL, figure


@figure("o3-05-what-an-intercept-says", size=(FULL, 2.2), kind="graph",
        alt="Points with a rising straight line that meets the vertical axis at 1.5 times ten to the minus three per second. The part under this height belongs to a second way without B.")
def views(c):
    page(c, FULL, 2.2)
    k2, k1 = 0.040, 1.5
    f = graph(c, (1.4, 1.3, 8.6, 4.6), (0, 0.10), (0, 6), r"$[\mathrm{B}]$, mol/L", r"$k_\mathrm{obs}$, in $10^{-3}\,\mathrm{s^{-1}}$",
              (0, 0.02, 0.04, 0.06, 0.08, 0.10), (0, 2, 4, 6), ["0", "0.02", "0.04", "0.06", "0.08", "0.10"])
    c.path([tuple(f(0, 0)), tuple(f(0.1, 0)), tuple(f(0.1, k1)), tuple(f(0, k1))], closed=True, color=None, fill=tint(OUT, 0.85), layer=UNDER)
    c.path([tuple(f(0, k1)), tuple(f(0.1, k1)), tuple(f(0.1, k1 + 100 * k2))], closed=True, color=None, fill=tint(IN, 0.88), layer=UNDER)
    f.curve(([0, 0.10], [k1, k1 + 100 * k2]), color="ink", width=1.3)
    c.segment(tuple(f(0, k1)), tuple(f(0.10, k1)), color=GREY, width=0.8, dash="dashed")
    xs = (0.02, 0.04, 0.06, 0.08, 0.10)
    f.errorbars(xs, [k1 + 1e3 * k2 * x + d for x, d in zip(xs, (0.06, -0.08, 0.05, -0.04, 0.03), strict=True)], yerr=0.12)
    f.errorbars([0], [k1], yerr=0.1, hollow=True)
    c.text(tuple(f(0.052, 0.72)), STRUT + "the way without B", color=OUT)
    c.text(tuple(f(0.077, 2.35)), STRUT + "the way with B", color=IN)
    c.text((9.0, 4.2), STRUT + "intercept", pos="right")
    c.text((9.0, 3.75), STRUT + r"$(1.5 \pm 0.1)\times 10^{-3}\,\mathrm{s^{-1}}$", pos="right")
    c.text((9.0, 2.95), STRUT + "with no B in the flask", pos="right")
    c.text((9.0, 2.5), STRUT + "A still fades", pos="right")
    model(c, 13.3, 0.25)
