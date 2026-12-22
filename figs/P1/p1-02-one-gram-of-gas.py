"""P1, Chapter 2, fig:mol-one-gram-of-gas. One gram of five gases as cubes, drawn to one scale."""

from _p1_02 import GAS, GAS_MASS, MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ORDER = ("H2", "CH4", "N2", "O2", "CO2")


@figure("p1-02-one-gram-of-gas", size=(FULL, 2.2), kind="drawing",
        alt="Five cubes, drawn to one scale, each with one gram of a gas at 25 degrees and 1 bar. Hydrogen 12.3 L and "
            "0.496 mol, methane 1.54 L and 0.062 mol, nitrogen 0.88 L and 0.036 mol, oxygen 0.77 L and 0.031 mol, "
            "carbon dioxide 0.56 L and 0.023 mol. A line of 10 cm shows the scale.")
def one_gram(c):
    x = 0.0
    for g in ORDER:
        litres = GAS[g] / GAS_MASS[g]
        a = (1000 * litres) ** (1 / 3)
        d, wide = 0.3 * a, max(1.3 * a, 14.5)
        x0 = x + (wide - a - d) / 2
        for pts in ([(x0, 0), (x0 + a, 0), (x0 + a, a), (x0, a)], [(x0, a), (x0 + a, a), (x0 + a + d, a + d), (x0 + d, a + d)],
                    [(x0 + a, 0), (x0 + a + d, d), (x0 + a + d, a + d), (x0 + a, a)]):
            c.polygon(pts, fill=tint(MARK, 0.86), width=0.8)
        c.label((x + wide / 2, a + d + 2.2), ch.tex(g), pos="center")
        c.text((x + wide / 2, -2.3), f"{litres:.3g} L" if litres > 1 else f"{litres:.2f} L")
        c.text((x + wide / 2, -5.4), f"{1 / GAS_MASS[g]:.3f} mol", color="mutedtext")
        x += wide + 1.2
    c.segment((x - 11.2, 23), (x - 1.2, 23), color=MARK, width=1.6)
    c.text((x - 6.2, 23), "10 cm", pos="above", color=MARK)
