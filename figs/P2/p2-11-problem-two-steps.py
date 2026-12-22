"""P2, Chapter 11, fig:ele-problem-two-steps. Two elements with a middle step, each drawn as rungs of the ladder."""

from _p2_11_table import E0

from chb.figlib import FULL, figure

SETS = ((0.0, (("Fe$^{3+}$ to Fe$^{2+}$", E0["Fe3"]), ("Fe$^{2+}$ to Fe", E0["Fe"])), "iron"),
        (8.2, (("O$_2$ to H$_2$O$_2$", E0["O2p"]), ("H$_2$O$_2$ to H$_2$O", E0["H2O2"])), "oxygen"))


@figure("p2-11-problem-two-steps", size=(FULL, 2.8), kind="graph",
        alt="Two small ladders with minus at the top. For iron, the step from iron two plus to the metal is at minus 0.41 volt, above the step from "
            "iron three plus to iron two plus at plus 0.77 volt. For oxygen, the step from oxygen to hydrogen peroxide is at "
            "plus 0.70 volt, above the step from peroxide to water at plus 1.76 volts.")
def two_steps(c):
    k = -2.0
    c.arrow((-0.7, k * -0.6), (-0.7, k * 1.95), color="muted", width=0.7)
    for v in (0, 1):
        c.segment((-0.8, k * v), (-0.6, k * v), color="muted", width=0.7)
        c.text((-0.95, k * v), f"{v} V", pos="left", gap=0)
    for x, rungs, name in SETS:
        for label, e in rungs:
            c.segment((x, k * e), (x + 2.4, k * e), width=1.8)
            c.text((x + 2.65, k * e), f"{label}, {e:.3f} V".replace("-", "−"), pos="right", gap=0)
        c.text((x + 1.2, k * 2.05), name)
