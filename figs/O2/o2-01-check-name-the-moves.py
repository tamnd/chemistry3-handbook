"""O2, Chapter 1, fig:mov-check-name. Three reactions without arrows, for a check question."""

from _o2 import page
from _o2_01 import mol, say
from _o2_lew import lew

from chb.figlib import FULL, figure, molecules

H = 2.9
ROWS = (("methyl-ethanoate", "NH_3", None, "acetamide", "CH_3OH"), ("pentan-3-one", "H^-\\text{, then }H_2O", None, "pentan-3-ol", None),
        ("ethanal", None, "formaldehyde", "3-hydroxypropanal", None))


@figure("o2-01-check-name-the-moves", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three reactions. 1: methyl acetate and ammonia give acetamide and methanol. 2: pentan-3-one and a hydride ion, then water, give pentan-3-ol. 3: ethanal and methanal with a base give 3-hydroxypropanal.")
def three(c):
    page(c, FULL, H)
    for k, (first, words, second, product, other) in enumerate(ROWS):
        y = 6.2 - 2.45 * k
        say(c, 0.2, y + 0.65, f"\\textbf{{{k + 1}}}", pos="right")
        mol(c, first, 2.1, y, 0.75)
        c.label((3.7, y), "+", pos="center")
        if second:
            formaldehyde(c, 4.75, y - 0.15)
        else:
            c.label((4.05, y), f"\\mathrm{{{words}}}", pos="right", gap=0)
        molecules.reaction_arrow(c, (6.75, y), "->", 1.3, above="a base" if k == 2 else "")
        mol(c, product, 9.7, y, 0.75)
        if other:
            c.label((11.2, y), "+", pos="center")
            c.label((11.6, y), f"\\mathrm{{{other}}}", pos="right", gap=0)


def formaldehyde(c, x, y):
    lew(c, {"C": ("C", 0, 0), "O": ("O", 0, 1), "a": ("H", -0.866, -0.5), "b": ("H", 0.866, -0.5)}, [("C", "O", 2), ("C", "a", 1), ("C", "b", 1)], (), (x, y - 0.15), 0.75)
