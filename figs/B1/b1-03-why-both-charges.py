"""B1, Chapter 3, fig:ami-shares. The forms of glycine at each pH, from the two pKa values of the free amino acid."""

import numpy as np
from _b1 import GROUPS, page
from _b1_03 import graph
from _b1_numbers import FREE, with_proton

from chb.figlib import FULL, figure


@figure("b1-03-why-both-charges", size=(FULL, 2.7), kind="graph",
        alt="A graph of the share of glycine in percent against the pH from 0 to 14. The form with a positive charge falls from 100 to 0 with its "
            "half at pH 2.35. The form with both charges is near 100 percent from pH 4 to pH 8. The form with a negative charge rises with its "
            "half at pH 9.78. The line of the form without a charge lies on the axis.")
def draw(c):
    page(c, FULL, 2.7)
    acid, amino = FREE["Gly"]
    at = graph(c, 1.35, 1.35, 11.6, 4.3, (0, 14), (0, 122), range(0, 15, 2), range(0, 101, 25), "pH", "share of the molecules in percent")
    ph = np.linspace(0, 14, 281)
    a, n = with_proton(ph, acid), with_proton(ph, amino)
    forms = {"plus": a * n, "both": (1 - a) * n, "minus": (1 - a) * (1 - n), "no": a * (1 - n)}
    assert np.allclose(sum(forms.values()), 1) and abs(np.interp(7, ph, forms["both"]) - 0.99831) < 1e-4
    assert forms["no"].max() < 2e-4
    for name, colour, dash in (("plus", GROUPS["plus"], "solid"), ("both", "ink", "solid"), ("minus", GROUPS["minus"], "solid"), ("no", "accent", "dashed")):
        c.path([at(x, 100 * y) for x, y in zip(ph, forms[name])], color=colour, width=1.7, dash=dash)
    c.label(at(0.1, 111), r"\mathrm{^+H_3N{-}CH_2{-}COOH}", pos="right", color=GROUPS["plus"])
    c.label(at(6.1, 111), r"\mathrm{^+H_3N{-}CH_2{-}COO^-}", pos="center", color="ink")
    c.label(at(12.0, 111), r"\mathrm{H_2N{-}CH_2{-}COO^-}", pos="center", color=GROUPS["minus"])
    c.label(at(6.1, 9), r"\mathrm{H_2N{-}CH_2{-}COOH}", pos="center", color="accent")
