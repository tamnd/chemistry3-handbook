"""Q2, Chapter 11, fig:chg-sentences. Four poor sentences and better ones, with our own numbers."""

from _q2_11 import FULL, GRADIENT, WARN, arrow, level, levels, oxygen, page, rect, true_minus, words

from chb.figlib import figure


@figure("q2-11-sentences-that-stay-true", size=(FULL, 2.75), kind="drawing",
        alt="Four pairs of cards. Each poor sentence on the left, for example the oxygen atom has a charge, has a better one on the right that names the rule, the method and "
            "the set or gives a measured number.")
def fig(c):
    page(c, FULL, 2.75)
    q, up = oxygen("methanol", "field"), levels("water", "B3LYP")[0]
    four = ((["The oxygen atom of methanol", f"has a charge of {true_minus(q, 1)}."], ["The fit to the field gives oxygen", f"{true_minus(q)} $e$ (B3LYP/def2-TZVP)."]),
            (["The HOMO of water lies", f"at {true_minus(up, 1)} eV."], ["The first electron costs 12.62 eV.", f"The level of B3LYP is at {true_minus(up, 1)} eV."]),
            (["Red is where it reacts."], ["From far away, a positive partner", "is drawn to this side."]),
            (["The lone pair points to the left."], ["One way to write the filled orbitals", "has a lobe on the left."]))
    words(c, 2.95, 6.65, "poor", color=WARN)
    words(c, 9.85, 6.65, "better", color=GRADIENT)
    for i, (a, b) in enumerate(four):
        y = 4.9 - 1.58 * i
        for x0, x1, s, color in ((0.1, 5.75, a, WARN), (6.4, 13.35, b, GRADIENT)):
            rect(c, x0, y, x1, y + 1.35, color=color, width=0.9)
            for j, line in enumerate(s):
                words(c, x0 + 0.2, y + 0.675 + 0.26 * (len(s) - 1) - 0.52 * j, line, pos="right", gap=0)
        arrow(c, (5.85, y + 0.675), (6.3, y + 0.675), width=1.0)
