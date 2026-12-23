"""S14, Chapter 2, fig:giv-rule-of-one-forty-four. The energy of one plus and one minus over their distance."""

from _s14_02 import MARK, MINUS, STRUT, page

from chb.figlib import figure
from chb.figlib import physics as ph


def energy(d):
    return -1.44 / d


@figure("s14-02-rule-of-one-forty-four", size=(4.75, 2.6), kind="graph",
        alt="A graph with the distance from 0 to 2 nm to the right and the energy in eV upward, all below zero. The curve passes minus 1.44 eV at 1 nm, minus 2.88 eV at 0.5 nm, "
            "and minus 5.76 eV at 0.25 nm.")
def rule_of_one_forty_four(c):
    page(c, 4.75, 2.6)
    f = ph.Frame(c, (0, 2), (-7, 0), box=(1.2, 0.95, 11.3, 5.8))
    f.axes("", "", xticks=(0.25, 0.5, 1, 1.5, 2), yticks=(-7, -6, -5, -4, -3, -2, -1, 0), over=(0.3, 0.2))
    c.text((6.2, 0.22), STRUT + "distance between the nuclei, in nm")
    c.text((1.35, 6.25), STRUT + "energy, in eV", pos="right", gap=0)
    f.curve(energy, 1.44 / 7, 2, color=MINUS, width=2.2)
    for d in (1.0, 0.5, 0.25):
        c.path([f(d, -7), f(d, energy(d)), f(0, energy(d))], color=MARK, width=0.8, dash="dashed")
        f.point(d, energy(d), color=MARK)
        # the lowest number stands to the right of the dashed line at 0.5 nm, so that no line runs through it
        c.label(f(d if d > 0.3 else 0.5, energy(d)), rf"{energy(d):.2f}\,\mathrm{{eV}}", pos="right" if d < 0.3 else "below right", color=MARK, gap=5)
