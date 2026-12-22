"""F4, Chapter 1, fig:nam-two-sugars. The atoms in one unit of table sugar and in one unit of sugar of lead."""

from _f4_names import MINUS, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"
UNITS = (("table sugar", "C12H22O11", (("C", 12), ("H", 22), ("O", 11)), None),
         ("sugar of lead", "Pb(CH3COO)2", (("Pb", 1), ("C", 4), ("H", 6), ("O", 4)), MINUS))
assert [sum(n for _, n in u[2]) for u in UNITS] == [45, 15]


@figure("f4-01-sugar-of-lead", size=(FULL, 2.0), aspect="auto", kind="particles",
        alt="The atoms of two units, counted out in rows. Table sugar: 12 carbon, 22 hydrogen, 11 oxygen. Sugar of lead: 1 lead, "
            "4 carbon, 6 hydrogen, 4 oxygen. The lead atom is far larger than the others in the drawing.")
def sugar_of_lead(c):
    page(c, FULL, 2.0)
    for left, (name, formula, atoms, colour) in zip((0.5, 8.4), UNITS):
        c.text((left, 4.75), STRUT + name, pos="right", gap=0, color=colour or "ink")
        c.label((left + 2.3, 4.75), ch.tex(formula, ""), pos="right", gap=0)
        y = 3.75
        for symbol, n in atoms:
            r = 0.46 if symbol == "Pb" else 0.2
            if symbol == "Pb":
                y -= 0.1
            c.text((left + 0.75, y), STRUT + f"{n} {symbol}", pos="left", gap=0)
            for k in range(n):
                step = 2 * r + 0.05
                el.atom(c, (left + 1.2 + r + step * (k % 12), y - 0.45 * (k // 12)), symbol, r=r, show="symbol" if symbol == "Pb" else "mark")
            y -= 1.0 if n <= 12 else 1.3
