"""S15, Chapter 3, fig:tbl-add-up-the-formula. The still of the moving figure add-up-the-formula: three formulas on the scale, atom by atom."""

from _s15 import STRUT, page
from _s15_03 import atoms_on, molar, weigh

from chb.figlib import FULL, figure

SCALES = ((2.3, "water", "H_2O", {"H": 2, "O": 1}, [["H", "H"], ["O"]]),
          (6.73, "chalk", "CaCO_3", {"Ca": 1, "C": 1, "O": 3}, [["Ca", "C"], ["O", "O", "O"]]),
          (11.16, "Ca(OH)2", "Ca(OH)_2", {"Ca": 1, "O": 2, "H": 2}, [["Ca"], ["O", "O"], ["H", "H"]]))
SUMS = {"water": [r"2 \times 1.008 + 16.00"], "chalk": [r"40.08 + 12.01", r"+\ 3 \times 16.00"],
        "Ca(OH)2": [r"40.08 + 2 \times 16.00", r"+\ 2 \times 1.008"]}


@figure("s15-03-add-up-the-formula", size=(FULL, 2.25), kind="drawing",
        alt="Three pocket scales. On the first the atoms H, H and O of water with 18.02 g. On the second Ca, C and three O of chalk with 100.1 g. On the third Ca, two O and two H of calcium hydroxide with 74.10 g. Under each scale stands the sum.")
def f(c):
    page(c, FULL, 2.25)
    for x, name, formula, atoms, rows in SCALES:
        m = molar(atoms)
        top = weigh(c, x, 1.55, (f"{m:.1f}" if m >= 100 else f"{m:.2f}") + " g", w=3.0)
        atoms_on(c, x, top, rows, r=0.36)
        c.label((x, 5.3), rf"\mathrm{{{formula}}}", pos="center", size="large")
        c.text((x, 1.2), STRUT + "one mole")
        for k, line in enumerate(SUMS[name]):
            c.label((x, 0.72 - 0.44 * k), line, pos="center")
