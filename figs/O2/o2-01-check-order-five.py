"""O2, Chapter 1, fig:mov-check-order. Five compounds for a check question."""

from _o2 import page
from _o2_01 import mol, tag
from _o2_lew import lew

from chb.figlib import FULL, figure

H = 1.0
ITEMS = ('propanal', 'n-methylethanamide', 'pentan-2-one', 'methyl-ethanoate', 'formaldehyde')


@figure("o2-01-check-order-five", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five skeletal formulas. A: propanal. B: N-methylacetamide. C: pentan-2-one. D: methyl acetate. E: methanal, with its two H atoms.")
def items(c):
    page(c, FULL, H)
    for k, name in enumerate(ITEMS):
        x, y = 1.375 + 2.65 * (k % 5), 2.54 * H - 1.250 - 2.5 * (k // 5)
        if name == "formaldehyde":
            lew(c, {"C": ("C", 0, 0), "O": ("O", 0, 1), "a": ("H", -0.866, -0.5), "b": ("H", 0.866, -0.5)}, [("C", "O", 2), ("C", "a", 1), ("C", "b", 1)], (), (x, y - 0.3), 0.7)
        else:
            mol(c, name, x, y - 0.1, 0.62)
        tag(c, "ABCDEF"[k], x - 1.125, y + 0.950)
