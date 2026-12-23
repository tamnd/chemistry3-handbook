"""O1, Chapter 1, fig:car-four-brothers. The four molecules C4H9Br. The carbon that holds the bromine has a dot, and the number of carbons that touch it."""

from _o1_01 import CENTRE, FOUR, IN, OUT, STRUT, WRONG, dots, holder, page, read, skeleton

from chb.figlib import FULL, figure, tint

COLOUR = {1: IN, 2: CENTRE, 3: OUT}
WORDS = {1: "one carbon", 2: "two carbons", 3: "three carbons"}
LINES = {"1-bromo-2-methylpropane": ("1-bromo-2-", "methylpropane"), "2-bromo-2-methylpropane": ("2-bromo-2-", "methylpropane")}
assert [holder(read(n))[1] for n in FOUR] == [1, 2, 1, 3]
assert len({read(n).smiles for n in FOUR}) == 4 and {read(n).formula for n in FOUR} == {"C4H9Br"}


@figure("o1-01-four-brothers", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Four skeletons with one bromine each: 1-bromobutane, 2-bromobutane, 1-bromo-2-methylpropane and 2-bromo-2-methylpropane. A dot marks the carbon that holds the bromine. "
            "One, two, one and three other carbons touch it.")
def brothers(c):
    page(c, FULL, 1.75)
    for k, name in enumerate(FOUR):
        mol, x = read(name), 1.72 + 3.34 * k
        n, count = holder(mol)
        colour = COLOUR[count]
        c.rounded_rect(x - 1.6, 1.12, x + 1.6, 4.35, 0.14, fill=tint(colour, 0.94), color=colour, width=0.9)
        dots(c, skeleton(c, mol, (x, 3.15), 0.62), [n], colour, r=0.11)
        c.text((x, 1.58), STRUT + WORDS[count], color=colour)
        for j, line in enumerate(LINES.get(name, (name,))):
            c.text((x, 0.75 - 0.45 * j), STRUT + line)
