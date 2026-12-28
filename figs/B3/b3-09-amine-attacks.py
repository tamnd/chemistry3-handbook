"""B3, Chapter 9, fig:rbs-amine-attacks. The arrows of the new bond: the amino group in A attacks the ester carbon in P."""

from _b3 import GREY, page
from _b3_01 import lines, panel, words
from _b3_07 import atom, bond, curl
from _b3_09_bond import double, left_side, right_side, tag
from chb.figlib import FULL, figure


@figure("b3-09-amine-attacks", size=(FULL, 3.4), aspect="auto", kind="mechanism",
        alt="Three panels. First the nitrogen of the amino acid in place A attacks the carbon of the ester in place P. Then the carbon has four bonds and one oxygen has a minus sign. At last the chain hangs on the amino acid in place A, and the transfer RNA in place P ends in OH.")
def amine(c):
    page(c, FULL, 3.4)
    heads = ("the attack", "in between", "after")
    feet = (["N gives a pair of", "electrons to C"], ["C has four bonds,", "one is too weak"], ["the chain hangs", "in place A"])
    for j in range(3):
        x0 = 0.06 + 4.47 * j
        panel(c, x0, 0.1, x0 + 4.36, 8.5, GREY, 0.97)
        words(c, x0 + 2.18, 8.1, heads[j])
        lines(c, x0 + 2.18, 7.2, feet[j], colour="mutedtext")
        if j == 0:
            o, k = left_side(c, x0, True, False)
            n = (x0 + 2.35, 4.75)
            right_side(c, x0, n, "$\\mathrm{H_2N}$")
            curl(c, (n[0] - 0.12, n[1] - 0.28), (k[0] + 0.16, k[1] + 0.08), -0.18)
            curl(c, (x0 + 0.98, 4.12), (x0 + 0.56, 4.44), -0.2)
        elif j == 1:
            o, k = left_side(c, x0, True, True)
            n = (x0 + 2.3, 4.3)
            bond(c, k, n)
            right_side(c, x0, n, "NH")
            curl(c, (x0 + 0.42, 4.0), ((x0 + 0.5 + k[0]) / 2 - 0.02, 3.86), -0.3)
            curl(c, (k[0] - 0.06, 3.3), (o[0] + 0.24, o[1] + 0.04), 0.2)
        else:
            left_side(c, x0, False, False)
            k, n = (x0 + 1.6, 4.65), (x0 + 2.35, 4.2)
            bond(c, k, n)
            double(c, k, (x0 + 1.6, 3.85))
            bond(c, k, (x0 + 1.0, 5.1))
            right_side(c, x0, n, "NH")
            atom(c, x0 + 1.6, 3.75, "O")
            tag(c, x0 + 0.95, 5.35, 1.3, ["chain"], GREY)
