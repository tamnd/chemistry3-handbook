"""F4, Chapter 2, fig:sym-ladder. Four ways to write acetic acid. Each step tells one thing more."""

from _f4_signs import COUNT, MARK, STRUT, page, tint
from _f4_skel import whole

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

COLOURS = "real"
MOL = molecules.structure("structures/acetic-acid.yaml")
A = ch.atoms_of(MOL.formula)
assert A == {"C": 2, "H": 4, "O": 2} == ch.atoms_of("CH3COOH")
STEPS = (("CH2O", "the ratio"), ("C2H4O2", "and the count"), ("CH3COOH", "and the groups"), (None, "and every bond"))


@figure("f4-02-ladder-of-formulas", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Four steps that go up from left to right, all for acetic acid. CH2O gives the ratio. C2H4O2 gives the count too. CH3COOH gives "
            "the groups too. The drawing gives every bond too.")
def ladder_of_formulas(c):
    page(c, FULL, 2.3)
    w = 3.15
    for k, (f, words) in enumerate(STEPS):
        x, y = 0.45 + w * k, 0.55 + 0.75 * k
        c.polygon([(x, 0.15), (x + w, 0.15), (x + w, y + 0.65), (x, y + 0.65)], fill=tint(MARK, 0.9 - 0.13 * k), color=None)
        c.segment((x, y + 0.65), (x + w, y + 0.65), color=MARK, width=2.0)
        if k:
            c.segment((x, y - 0.1), (x, y + 0.65), color=MARK, width=2.0)
        c.text((x + w / 2, y + 0.25), STRUT + words)
        if f:
            c.label((x + w / 2, y + 1.15), ch.tex(f), pos="center")
        else:
            whole(c, MOL, (x + w / 2, y + 1.95), bond=0.72)
    c.text((0.45, 5.35), STRUT + "acetic acid, four times", pos="right", gap=0, color=COUNT)
