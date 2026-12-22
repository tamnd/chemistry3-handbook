"""F4, Chapter 4, fig:cpx-ending-o. From the name of an ion or a molecule to its name as a ligand."""

from _f4_tags import COUNT, MARK, MINUS, page, tag

from chb.figlib import FULL, figure
from chb.figlib import elements as el

IONS = (("chlorid", "Cl", -1, 1.15), ("hydroxid", "OH", -1, 1.4), ("cyanid", "CN", -1, 1.1), ("nitrit", "NO_2", -1, 0.9),
        ("carbonat", "CO_3", -2, 1.35))
OTHER = (("water", "H_2O", "aqua"), ("ammonia", "NH_3", "ammine"), ("carbon monoxide", "CO", "carbonyl"),
         ("nitrogen monoxide", "NO", "nitrosyl"), ("pyridine", "C_5H_5N", "pyridine"))


@figure("f4-04-ending-o", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Left, five ions: chloride, hydroxide, cyanide, nitrite and carbonate change the last letter e to o and become "
            "chlorido, hydroxido, cyanido, nitrito and carbonato. Right, molecules: water is aqua, ammonia is ammine, "
            "carbon monoxide is carbonyl, nitrogen monoxide is nitrosyl, and pyridine keeps its name.")
def ending_o(c):
    page(c, FULL, 2.45)
    c.text((0.1, 5.8), r"\strut ions: the last letter changes", pos="right", gap=0, color=MARK)
    c.text((7.3, 5.8), r"\strut molecules: four have a name of their own", pos="right", gap=0, color=COUNT)
    c.segment((6.85, 0.1), (6.85, 6.0), color="light", width=0.8)
    for k, (stem, sym, q, w) in enumerate(IONS):
        y = 4.65 - 1.08 * k
        c.label((0.1, y + 0.31), el.formula(sym, q), pos="right", gap=0)
        u = tag(c, 1.25, y, stem, w)
        tag(c, u, y, "e", 0.36, MINUS)
        c.arrow((3.3, y + 0.31), (3.85, y + 0.31), width=0.9)
        u = tag(c, 4.1, y, stem, w)
        tag(c, u, y, "o", 0.36, MARK)
    for k, (alone, sym, words) in enumerate(OTHER):
        y = 4.65 - 1.08 * k
        c.label((7.3, y + 0.31), rf"\mathrm{{{sym}}}", pos="right", gap=0)
        c.text((8.4, y + 0.31), r"\strut " + alone, pos="right", gap=0)
        c.arrow((11.28, y + 0.31), (11.66, y + 0.31), width=0.9)
        tag(c, 11.75, y, words, 1.5, COUNT if k < 4 else None)
