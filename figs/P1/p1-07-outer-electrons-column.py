"""P1, Chapter 7, fig:per-outer-electrons. Two columns of the table: the outer electrons are the same all the way down."""

from _p1_07 import boxes, hund, measured

from chb.figlib import FULL, figure
from chb.figlib import elements as el

FIRST = {"H": 13.60, "Li": 5.39, "Na": 5.14, "K": 4.34, "Rb": 4.18, "Cs": 3.89}      # eV, NIST ASD


@figure("p1-07-outer-electrons-column", size=(FULL, 3.0), kind="drawing",
        alt="Left: hydrogen, lithium, sodium, potassium, rubidium and caesium, each with one electron in the last s box, from 1s to 6s, and "
            "the energy to take it, falling from 13.60 to 3.89 eV. Right: fluorine, chlorine, bromine and iodine, each with two electrons "
            "in the last s box and five in the last p boxes.")
def outer(c):
    core = {"H": "", "Li": "He", "Na": "Ne", "K": "Ar", "Rb": "Kr", "Cs": "Xe", "F": "He", "Cl": "Ne", "Br": "Ar", "I": "Kr"}
    c.text((2.4, 0.15), "column 1", pos="center")
    c.text((11.2, 0.15), "column 17", pos="center")
    for i, (s, e) in enumerate(FIRST.items(), 1):
        y, held = -1.15 * i, measured(s)
        assert held[f"{i}s"] == 1 and list(held)[-1] == f"{i}s"
        c.label((0.6, y + 0.3), rf"_{{{el.element(s).number}}}\mathrm{{{s}}}", pos="left", gap=0)
        if core[s]:
            c.label((1.9, y + 0.3), rf"[\mathrm{{{core[s]}}}]", pos="left", gap=0)
        boxes(c, 2.2, y, [1], "", u=0.6)
        c.label((2.85, y + 0.3), rf"\mathrm{{{i}s}}", pos="right", gap=2)
        c.text((3.8, y + 0.3), f"{e:.2f} eV", pos="right")
    for i, s in enumerate(("F", "Cl", "Br", "I"), 2):
        y, held = -1.15 * i, measured(s)
        assert held[f"{i}s"] == 2 and held[f"{i}p"] == 5
        c.label((7.7, y + 0.3), rf"_{{{el.element(s).number}}}\mathrm{{{s}}}", pos="left", gap=0)
        x = 9.0
        c.label((x - 0.1, y + 0.3), rf"[\mathrm{{{core[s]}}}]", pos="left", gap=0)
        if f"{i - 1}d" in held and i > 3:
            c.label((x + 0.05, y + 0.3), rf"{i - 1}\mathrm{{d}}^{{10}}", pos="right", gap=0, size="footnotesize")
        boxes(c, 9.9, y, [2], "", u=0.6)
        c.label((10.2, y + 0.6), rf"\mathrm{{{i}s}}", pos="above", gap=1, size="footnotesize", tick=True)
        boxes(c, 10.8, y, hund("2p", 5), "", u=0.6)
        c.label((11.7, y + 0.6), rf"\mathrm{{{i}p}}", pos="above", gap=1, size="footnotesize", tick=True)
    c.view(-0.4, 13.4, -7.1, 0.5)
