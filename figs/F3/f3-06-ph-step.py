"""F3, Chapter 6, fig:prp-ph-step. The curve from pH to concentration, and a step of 0.02."""

from _f3_06 import MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def conc(p):
    """In 10^-5 mol/L."""
    return 10 ** (5 - p)


assert f"{conc(4.30):.2f} {conc(4.32):.2f} {conc(4.28):.2f} {50 * (conc(4.28) - conc(4.32)) / conc(4.30):.1f}" == "5.01 4.79 5.25 4.6"


@figure("f3-06-ph-step", size=(WIDE * 1.1, 2.7), aspect="auto", kind="graph",
        alt="A falling curve of the concentration of hydrogen ions against pH from 4.20 to 4.40. A blue piece of the lower axis from 4.28 to 4.32 goes up "
            "to the curve and across to a red piece of the side axis from 4.79 to 5.25.")
def ph_step(c):
    f = ph.Frame(c, (4.20, 4.41), (3.8, 6.5))
    f.axes("", "", xticks=(4.20, 4.25, 4.30, 4.35, 4.40), xticklabels=["4.20", "4.25", "4.30", "4.35", "4.40"], yticks=(4, 5, 6), over=(0, 0))
    c.text(f(4.30, 3.25), "pH")
    c.text(f(4.20, 6.72), r"hydrogen ions, in $10^{-5}$ mol/L", pos="right", gap=0)
    c.path([f(4.20 + 0.002 * i, conc(4.20 + 0.002 * i)) for i in range(101)], width=1.7)
    for p in (4.28, 4.32):
        c.segment(f(p, 3.8), f(p, conc(p)), color=READ, width=0.9, dash="dashed")
        c.segment(f(p, conc(p)), f(4.20, conc(p)), color=MEAN, width=0.9, dash="dashed")
    c.segment(f(4.28, 3.8), f(4.32, 3.8), color=READ, width=3.6)
    c.segment(f(4.20, conc(4.28)), f(4.20, conc(4.32)), color=MEAN, width=3.6)
    c.point(f(4.30, conc(4.30)), r=3.0)
    c.text(f(4.325, 4.0), "± 0.02", pos="right", gap=0, color=READ)
    c.text(f(4.204, 5.04), r"± 0.23, or 4.6\%", pos="right", gap=0, color=MEAN)
