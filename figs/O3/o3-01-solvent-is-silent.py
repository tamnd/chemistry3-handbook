"""O3, Chapter 1: solvent is silent."""

from _o3_01 import MODELS, axes, lines, molecules, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-01-solvent-is-silent", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="The rate against the concentration of A in water. The line for a pass without water and the line for a pass with two "
            "water molecules are the same straight line through zero.")
def solvent_is_silent(c):
    page(c, FULL, 2.35)
    at = axes(c, (1.6, 8.4, 1.1, 5.2), (0, 0.10), (0, 1.0), [0, 0.02, 0.04, 0.06, 0.08, 0.10], [0, 0.5, 1.0], "concentration of A in mol/L", "rate, largest value 1", ywords=["0", "0.5", "1.0"])
    c.segment(at(0, 0), at(0.1, 1.0), color=tint(MODELS["A"], 0.35), width=4.0)
    c.segment(at(0, 0), at(0.1, 1.0), color="ink", width=1.2, dash="dashed")
    c.segment((9.0, 4.4), (9.9, 4.4), color=tint(MODELS["A"], 0.35), width=4.0)
    lines(c, 10.1, 4.4, ["no water", "on the pass"], pos="right")
    c.segment((9.0, 3.0), (9.9, 3.0), color="ink", width=1.2, dash="dashed")
    lines(c, 10.1, 3.0, ["two water molecules", "on the pass"], pos="right")
    words(c, 9.0, 1.7, "$[\\mathrm{H_2O}] = 55\\ \\mathrm{mol/L}$", "mutedtext", pos="right")
