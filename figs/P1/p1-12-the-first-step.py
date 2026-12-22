"""P1, Chapter 12, fig:mag-the-first-step. Why oxygen and hydrogen can wait: the first hydrogen atom costs energy."""

from _p1_12 import DOWN, UP

from chb.figlib import FULL, figure

UPHILL = 58.0 * 4.184                      # kJ/mol, the calculated value in the paper of 2017
WATER = -241.8                             # kJ/mol, one mole of water as a gas
assert round(UPHILL) == 243


@figure("p1-12-the-first-step", size=(FULL, 2.35), kind="energy-profile",
        alt="Three levels of energy. Hydrogen and oxygen stand at zero. A step up of 243 kilojoules per mole leads to a hydrogen "
            "atom and HO2. Far below zero, at minus 242, stand water and half a molecule of oxygen.")
def first_step(c):
    c.fixed = 1.0
    k = 0.0085
    for x, e, words, col in ((0, 0, r"\mathrm{H_2 + O_2}", "ink"), (4.4, UPHILL, r"\mathrm{H + HO_2}", UP),
                             (8.8, WATER, r"\mathrm{H_2O + \tfrac12 O_2}", DOWN)):
        c.segment((x, k * e), (x + 2.6, k * e), color=col, width=1.8)
        c.label((x + 1.3, k * e), words, pos="above", gap=4)
        c.label((x + 1.3, k * e), {0: "0"}.get(e, rf"{'+' if e > 0 else '-'}{abs(e):.0f}\ \mathrm{{kJ/mol}}"), pos="below", gap=4,
                size="footnotesize")
    c.segment((2.6, 0), (4.4, k * UPHILL), color="muted", width=0.7, dash="dashed")
    c.segment((7.0, k * UPHILL), (8.8, k * WATER), color="muted", width=0.7, dash="dashed")
    c.text((3.3, 0.35 * k * UPHILL), "the first step", pos="right", gap=8)
    c.text((8.2, 0.1), "many more steps", pos="right", gap=8)
