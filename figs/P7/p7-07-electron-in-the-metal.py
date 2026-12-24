"""P7, Chapter 7, fig:btv-electron-in-the-metal. The electrons of the metal at three potentials, beside one step in the water."""

from _p7 import METAL, REDUCED, STRUT, page, tint
from _p7_07 import BACK, F

from chb.figlib import FULL, figure

VOLTS = (-0.2, 0.0, 0.2)
SCALE = 0.052                                                               # cm for one kJ/mol
assert round(F * 0.2 / 1000, 1) == 19.3


@figure("p7-07-electron-in-the-metal", size=(FULL, 2.7), kind="graph",
        alt="Three pictures on one scale of energy. In each a metal is a grey column that is filled with electrons up to a level, and beside it stands a "
            "step in the water, always at the same height. At minus 0.2 volts the electrons reach 19.3 kilojoules for each mole above the step, at "
            "0 volts they are level with it, at plus 0.2 volts they end 19.3 below it.")
def metal(c):
    page(c, FULL, 2.7)
    zero = 3.45
    c.segment((0.9, zero), (13.1, zero), dash="dotted", width=0.8)
    for k, v in enumerate(VOLTS):
        x, top = 1.2 + 4.15 * k, zero - SCALE * F * v / 1000
        c.path([(x, 1.35), (x + 1.4, 1.35), (x + 1.4, top), (x, top)], closed=True, color=None, fill=tint(METAL, 0.72), layer=BACK)
        c.path([(x, 5.6), (x, 1.35), (x + 1.4, 1.35), (x + 1.4, 5.6)], color=METAL, width=1.2)
        c.segment((x, top), (x + 1.4, top), width=1.8)
        c.segment((x + 2.0, zero), (x + 3.2, zero), color=REDUCED, width=2.4)
        c.text((x + 0.7, 2.0), STRUT + "electrons", pos="center")
        if v:
            c.arrow((x + 1.65, zero), (x + 1.65, top), width=0.9)
            c.text((x + 1.75, (zero + top) / 2), STRUT + ("19.3" if v < 0 else r"$-19.3$"), pos="right", gap=1)
        c.text((x + 1.5, 0.85), STRUT + ("at rest" if not v else rf"$\eta = {v:+.1f}$ V"), pos="center")
    c.text((3.2, 3.05), STRUT + "step in", pos="right", color=REDUCED, gap=0)
    c.text((3.2, 2.65), STRUT + "the water", pos="right", color=REDUCED, gap=0)
    c.text((1.2, 6.2), STRUT + "energy of one mole of electrons, in kJ/mol", pos="right", gap=0)
