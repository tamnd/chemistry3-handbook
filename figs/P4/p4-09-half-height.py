"""P4, Chapter 9, fig:alo-half-height. The two curves with a level axis from 0 to 1, and the two places of one half."""

from _p4_09 import CURVE, FULL, INK, KBAR, SIMPLE, SMALL, frame, halfway, math, page, powers, ratio, real, simple, text

from chb.figlib import figure

H = 2.8
HALF = {"real": halfway(0.5), "simple": halfway(0.5, simple)}
assert (f"{HALF['real']:.2e}", f"{HALF['simple']:.1e}") == ("2.96e+04", "2.3e+03")
assert [f"{halfway(s, g):.2g}" for g in (simple, real) for s in (0.1, 0.9)] == ["2.6e+02", "2.1e+04", "7.8e+02", "2.2e+07"]


@figure("p4-09-half-height", size=(FULL, H), kind="graph",
        alt="The constant as a share of its limit, from 0 to 1, against the pressure on powers of ten. The law of Lindemann is a steep step with one half at 2300 pascals. The recommended curve is wider, "
            "and it has one half at 30,000 pascals.")
def half(c):
    page(c, FULL, H)
    f = frame(c, (0, 8), (0, 1), (1.5, 0.95, 10.4, 6.1))
    xt, xl = powers(0, 8, 2)
    f.axes("p", KBAR, r"\mathrm{Pa}", "", xticks=xt, xticklabels=xl, yticks=(0, 0.5, 1), yticklabels=("0", "0.5", "1"), over=0.3)
    f.curve(lambda p: simple(ratio(10 ** p)), 0, 8, color=SIMPLE, width=1.0)
    f.curve(lambda p: real(ratio(10 ** p)), 0, 8, color=CURVE, width=2.6)
    for name, col in (("simple", SIMPLE), ("real", CURVE)):
        x = math.log10(HALF[name])
        c.segment(f(x, 0), f(x, 0.5), color=col, width=0.8, dash="dashed")
        c.circle(f(x, 0.5), 0.09, n=30, color=col, fill=col)
    text(c, *f(3.36, 0.5), "2300 Pa", SIMPLE, "left", gap=5, size=SMALL)
    text(c, *f(4.6, 0.44), "30,000 Pa", CURVE, "right", gap=2, size=SMALL)
    text(c, *f(3.55, 0.8), "Lindemann", SIMPLE, "left", gap=2, size=SMALL)
    text(c, *f(5.4, 0.68), "recommended", CURVE, "right", gap=4, size=SMALL)
    assert INK
