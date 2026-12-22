"""F4, Chapter 3, fig:sal-oxygen-ladder. Four ions of chlorine and oxygen with their names, one oxygen more on each step."""

from _f4_ions import ion
from _f4_tags import COUNT, MARK, MINUS, page, tag

from chb.figlib import FULL, figure
from chb.figlib import elements as el

STEPS = (("hypochlorite", "ClO", "hypo", "ite"), ("chlorite", "ClO_2", "", "ite"), ("chlorate", "ClO_3", "", "ate"),
         ("perchlorate", "ClO_4", "per", "ate"))


@figure("f4-03-oxygen-ladder", size=(FULL, 3.2), aspect="auto", kind="structure",
        alt="A staircase with four steps, each with one oxygen more. Hypochlorite, ClO, one negative charge, is the "
            "lowest. Then come chlorite, ClO2, chlorate, ClO3, and perchlorate, ClO4, each with one negative charge. "
            "The names are cut into parts: hypo, chlor, ite; chlor, ite; chlor, ate; per, chlor, ate.")
def oxygen_ladder(c):
    page(c, FULL, 3.2)
    for i, (name, sym, front, end) in enumerate(STEPS):
        x, y = 0.2 + 3.32 * i, 0.55 + 0.85 * i
        c.path([(x, y - 0.12), (x + 3.2, y - 0.12)], width=1.6)
        if i:
            c.path([(x, y - 0.97), (x, y - 0.12)], width=1.6)
        w = 0.98 if front == "hypo" else 0.75
        u = x + (3.2 - (w if front else 0) - 1.95) / 2
        if front:
            u = tag(c, u, y, front, w, COUNT)
        u = tag(c, u, y, "chlor", 1.15, MINUS)
        tag(c, u, y, end, 0.8, MARK)
        c.label((x + 1.6, y + 0.98), el.formula(sym, -1), pos="center")
        ion(c, name, x + 1.6, y + {0: 1.7, 1: 1.75, 2: 2.1, 3: 2.4}[i], bond=0.74)
