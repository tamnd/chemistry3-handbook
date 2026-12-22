"""F4, Chapter 1, fig:nam-sweet. Sugar of lead in three views: 4 lead ions and 8 acetate ions."""

from _f4_names import MINUS, heap

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

COLOURS = "real"


def acetate(c, x, y, s=1.0, turn=1):
    """The acetate ion as a flat sketch of touching balls. The oxygens are on the right, or with turn=-1 on the left."""
    for dx, dy in ((-0.95, 0.42), (-0.95, -0.42), (-1.1, 0.0)):
        el.atom(c, (x + turn * dx * s, y + dy * s), "H", r=0.24 * s, show="mark")
    for dy in (0.55, -0.55):
        el.atom(c, (x + turn * 0.72 * s, y + dy * s), "O", r=0.42 * s, show="mark")
    for dx in (-0.52, 0.2):
        el.atom(c, (x + turn * dx * s, y), "C", r=0.38 * s, show="mark")


@figure("f4-01-sweet-is-not-sugar", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of sugar of lead. What you see: a heap of white crystals. What the particles do: four lead ions with "
            "two positive charges each and eight acetate ions. What the symbols say: Pb(CH3COO)2, lead(II) acetate, danger, a "
            "poison.")
def sweet_is_not_sugar(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.path([(0.7, 3.4), (1.5, 2.5), (8.5, 2.5), (9.3, 3.4)], width=1.2)
    heap(see, 5, 2.9, 6.8, 3.0, grains=15)
    see.text((5, 1.2), "white crystals", pos="center", color="muted")
    for k in range(4):
        x, y = (4.5, 5.5)[k % 2], 1.15 + 2.37 * k
        el.atom(do, (x, y), "Pb", r=0.8, charge=2, size="scriptsize")
        acetate(do, x - 2.15, y, 1.08)
        acetate(do, x + 2.15, y, 1.08, turn=-1)
    symbols.label((5, 7.6), ch.tex("Pb(CH3COO)2", ""), pos="center")
    symbols.text((5, 5.9), "lead(II) acetate", pos="center")
    symbols.text((5, 4.0), "danger", pos="center", color=MINUS)
    symbols.text((5, 2.3), "a poison", pos="center", color=MINUS)
