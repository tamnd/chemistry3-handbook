"""P7, Chapter 3, fig:com-which-formula-when. A small guide: how thick is the cloud, compared with an ion?"""

from _p7 import ANION, CATION, STRUT, page
from _p7_03 import haze, thick

from chb.figlib import FULL, MARK, figure

ROWS = ((0.001, "up to 0.005 mol/kg", "much thicker", ("the limiting law,", "from charges only")),
        (0.05, "0.005 to 0.1 mol/kg", "a few ions thick", ("a size for your salt,", "or a rule for all")),
        (0.5, "0.1 to 0.5 mol/kg", "as thin as an ion", ("a table of your salt,", "and a rule with care")),
        (1.0, "above 0.5 mol/kg", "thinner than an ion", ("only a table", "of your salt")))


@figure("p7-03-which-formula-when", size=(FULL, 2.7), kind="drawing",
        alt="Four columns from thin to strong solutions, each with an ion and its Debye length to scale. Up to 0.005 mol/kg: the limiting law. From 0.005 to "
            "0.1: a size for the salt or a rule for all. From 0.1 to 0.5: a table, and a rule with care. Above 0.5: only a table.")
def guide(c):
    page(c, FULL, 2.7)
    k = 0.155
    for n, (m, words, thickness, lines) in enumerate(ROWS):
        x = 1.75 + 3.32 * n
        r = k * thick(m)
        haze(c, x, 4.3, r, out=1.35 if n == 0 else 2.4, dark=0.8)
        c.circle((x, 4.3), r, width=0.8, dash="dashed" if n < 2 else "solid", color=ANION)
        c.circle((x, 4.3), k * 0.18, color=CATION, width=0.2, fill=CATION, layer=MARK)
        c.text((x, 6.45), STRUT + words)
        c.text((x, 1.95), STRUT + thickness, color=ANION)
        c.text((x, 1.15), STRUT + lines[0])
        c.text((x, 0.72), STRUT + lines[1])
        if n:
            c.segment((x - 1.66, 0.4), (x - 1.66, 6.6), color="muted", width=0.5)
