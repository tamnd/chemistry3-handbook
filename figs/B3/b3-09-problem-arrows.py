"""B3, Chapter 9, fig:rbs-problem-arrows. Three drawings of the attack for a problem; two of them have a mistake."""

from _b3 import GREY, page
from _b3_01 import panel, words
from _b3_07 import curl
from _b3_09_bond import left_side, right_side
from chb.figlib import FULL, figure


@figure("b3-09-problem-arrows", size=(FULL, 2.9), aspect="auto", kind="mechanism",
        alt="Three drawings of the ester in place P and the amino group in place A. In A the arrow starts at the carbon of the ester and ends at the nitrogen, and a second one goes from the C to O double bond to its oxygen. In B one arrow goes from the nitrogen to the carbon, and there is no other arrow. In C one arrow goes from the nitrogen to the carbon and one from the double bond to its oxygen.")
def arrows(c):
    page(c, FULL, 2.9)
    for j, name in enumerate("ABC"):
        x0 = 0.06 + 4.47 * j
        panel(c, x0, 0.1, x0 + 4.36, 7.25, GREY, 0.97)
        words(c, x0 + 0.35, 6.85, name)
        _, k = left_side(c, x0, True, False)
        n = (x0 + 2.35, 4.75)
        right_side(c, x0, n, "$\\mathrm{H_2N}$")
        a, b = (n[0] - 0.12, n[1] - 0.28), (k[0] + 0.16, k[1] + 0.08)
        if name == "A":
            curl(c, b, a, 0.18)
        else:
            curl(c, a, b, -0.18)
        if name != "B":
            curl(c, (x0 + 0.98, 4.12), (x0 + 0.56, 4.44), -0.2)
