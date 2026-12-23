"""S15, Chapter 12, fig:sig-round-at-the-end. The sum for 4.97 g on two sheets, once with all digits and once cut too early."""

from _s15 import GREY, STRUT, page
from _s15_12 import M_GAS, M_SODA, SAID, card, cross, gas, tick

from chb.figlib import FULL, figure

assert f"{4.97 / M_SODA:.8f}" == "0.05915962" and f"{gas(4.97):.2f}" == "2.60" and f"{0.06 * M_GAS:.2f}" == "2.64"


@figure("s15-12-round-at-the-end", size=(FULL, 1.75), kind="drawing",
        alt=("Two sheets with the sum for 4.97 g of soda. Left: divided by 84.01 g/mol it is 0.05915962 mol, times 44.01 g/mol it is 2.60 g. "
             "Right: the moles are cut to 0.06 mol, and the same step gives 2.64 g."))
def draw(c):
    page(c, FULL, 1.75)
    for x, head, mol, end, yes in ((3.4, "cut once, at the end", "0.05915962 mol", "2.60 g", True), (10.05, "cut too early", "0.06 mol", "2.64 g", False)):
        card(c, x - 3.15, 0.15, x + 3.15, 4.3, GREY)
        c.text((x, 3.9), STRUT + head)
        c.text((x, 3.15), STRUT + r"4.97 g $\div$ 84.01 g/mol")
        c.text((x, 2.45), STRUT + "= " + mol, color="ink" if yes else SAID)
        c.text((x, 1.65), STRUT + r"$\times$ 44.01 g/mol")
        c.text((x, 0.75), STRUT + "= " + end, size="large")
        (tick if yes else cross)(c, x + 1.6, 0.75)
