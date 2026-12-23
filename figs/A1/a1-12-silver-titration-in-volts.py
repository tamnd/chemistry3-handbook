"""A1, Chapter 12, fig:elc-silver-volts. Iodide and chloride with silver nitrate, followed by a silver wire."""

from _a1_12 import ANALYTE, PRODUCT, RIGHT, S, STRUT, W, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

K_I, K_CL = 8.5e-17, 1.8e-10             # the solubility products of silver iodide and silver chloride
V0, C0, CT = 50.0, 0.0100, 0.100
ZERO = 595                               # mV: the potential 0.800 V of silver less the 0.205 V of the reference


def volts(v):
    """The voltage after v mL, from the balance of the silver."""
    vol, n = V0 + v, V0 * C0
    lo, hi = -18.0, 0.0
    for _ in range(80):
        x = (lo + hi) / 2
        ag = 10 ** x
        need = vol * ag + sum(max(0.0, n - vol * k / ag) for k in (K_I, K_CL))
        lo, hi = (x, hi) if need < CT * v else (lo, x)
    return ZERO + S * lo


assert [round(volts(v)) for v in (0.5, 4.9, 6, 9.9, 11, 15)] == [-234, -135, 145, 242, 430, 470]


@figure("a1-12-silver-titration-in-volts", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The voltage of a silver wire against the volume of silver nitrate. It rises slowly from minus 234 mV, jumps at 5 mL to 139 mV, rises slowly again and jumps at 10 mL to above 370 mV. The end of the "
            "iodide is at 5 mL, that of the chloride at 10 mL.")
def silver(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 15.5), (-300, 520), box=(1.7, 1.1, W - 0.6, 6.0))
    f.axes("", "", xticks=range(0, 16, 1), yticks=range(-300, 501, 100), grid=True)
    c.text((W - 0.6, 0.3), STRUT + "silver nitrate added in mL", pos="left", gap=0)
    c.text((1.7, 6.5), "mV", pos="right", gap=0)
    vs = sorted([0.1 + 0.05 * k for k in range(299)] + [m + s * 10 ** -e for m in (5, 10) for s in (-1, 1) for e in (1.5, 2, 2.5, 3, 3.5, 4)])
    c.path([f(v, volts(v)) for v in vs], color=RIGHT, width=1.8)
    for m, ink, words in ((5, PRODUCT, "the iodide is gone"), (10, ANALYTE, "the chloride is gone")):
        c.path([f(m, -300), f(m, 500)], color=ink, width=1.1, dash="dashed")
        c.text(f(m, 440 if m == 5 else -150), STRUT + words, pos="left" if m == 5 else "right", gap=5, color=ink)
    c.text(f(2.5, volts(2.5)), "AgI falls", pos="above", gap=6)
    c.text(f(7.5, volts(7.5)), "AgCl falls", pos="below", gap=6)
