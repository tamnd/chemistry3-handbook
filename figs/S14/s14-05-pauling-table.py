"""S14, Chapter 5, fig:une-pauling-table. The electronegativities of the main groups as columns: higher and darker is a stronger pull."""

from _s14_05 import CHI, MARK, page
from chb.figlib import FULL, figure, tint

ROWS = [["H"] + [None] * 6 + ["He"], ["Li", "Be", "B", "C", "N", "O", "F", "Ne"], ["Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar"],
        ["K", "Ca", "Ga", "Ge", "As", "Se", "Br", "Kr"], ["Rb", "Sr", "In", "Sn", "Sb", "Te", "I", "Xe"]]
GROUPS = ("1", "2", "13", "14", "15", "16", "17", "18")
assert max(CHI, key=CHI.get) == "F" and not {"He", "Ne", "Ar"} & set(CHI)


@figure("s14-05-pauling-table", size=(FULL, 3.2), kind="periodic-table",
        alt="The main groups of the periodic table. On each symbol stands a column with its electronegativity. The columns grow from left to right and from "
            "below to above. Fluorine has the highest, 3.98. The lowest, 0.82, are potassium and rubidium. Helium, neon and argon have no column.")
def table(c):
    page(c, FULL, 3.2)
    w, high, k = 1.55, 1.5, 0.185
    for i, g in enumerate(GROUPS):
        c.label((1.2 + w * i, 7.72), g, pos="center", size="footnotesize", color="muted")
    for j, row in enumerate(ROWS):
        y = 6.45 - high * j
        for i, s in enumerate(row):
            if s is None:
                continue
            x = 1.2 + w * i
            tail = set(s) & set("gpy")
            c.label((x, y - 0.24), rf"\smash[b]{{\mathrm{{{s}}}}}" if tail else rf"\mathrm{{{s}}}", pos="center", box=(0.4, 0.25), color="ink" if s in CHI else "muted")
            c.segment((x - 0.6, y), (x + 0.6, y), color="muted", width=0.7)
            if s not in CHI:
                continue
            v = CHI[s]
            top = y + k * v
            pale = 0.9 - 0.9 * (v - 0.8) / 3.2
            c.path([(x - 0.5, y), (x + 0.5, y), (x + 0.5, top), (x - 0.5, top)], closed=True, fill=tint(MARK, pale), color=MARK, width=0.6)
            c.label((x, top), f"{v:.2f}", pos="above", size="footnotesize", gap=1.2)
