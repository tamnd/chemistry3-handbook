"""S14, Chapter 5, fig:une-up-and-to-the-right. The two walks along which the pull grows, each with its reason."""

import math

from _s14_05 import CHI, MARK, PLUS, page, words
from chb.figlib import FULL, figure, tint

ROWS = [["H"] + [None] * 7, ["Li", "Be", "B", "C", "N", "O", "F", None], ["Na", "Mg", "Al", "Si", "P", "S", "Cl", None],
        ["K", "Ca", "Ga", "Ge", "As", "Se", "Br", "Kr"], ["Rb", "Sr", "In", "Sn", "Sb", "Te", "I", "Xe"]]


def shells(c, x, y, n, protons, k=0.17):
    """An atom with n shells and its number of protons."""
    for j in range(n, 0, -1):
        c.circle((x, y), 0.2 + k * j, color="muted", width=0.8, fill="white")
    c.circle((x, y), 0.22, fill=PLUS, color=None)
    c.label((x, y), str(protons), pos="center", color="white", size="footnotesize")
    a = math.radians(50)
    for s in (-0.12, 0.12):
        c.circle((x + (0.2 + k * n) * math.cos(a + s), y + (0.2 + k * n) * math.sin(a + s)), 0.05, fill=MARK, color=None)


@figure("s14-05-up-and-to-the-right", size=(FULL, 3.0), kind="periodic-table",
        alt="The main groups of the periodic table in shades that get darker to the right and upward. Below the table an arrow points to the right, from an "
            "atom with 3 protons to an atom with 9 protons, both with two shells. At the right an arrow points up, from an atom with five shells to one with two.")
def walks(c):
    page(c, FULL, 3.0)
    w, h = 0.98, 0.78
    for j, row in enumerate(ROWS):
        for i, s in enumerate(row):
            if s is None:
                continue
            x, y = 1.0 + w * i, 6.9 - h * j
            v = CHI[s]
            c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], closed=True,
                   fill=tint(MARK, 0.9 - 0.9 * (v - 0.8) / 3.2), color="muted", width=0.6)
            tex = rf"\mathrm{{{s}}}"
            c.label((x, y), rf"\smash[b]{{{tex}}}" if set(s) & set("gpy") else tex, pos="center", box=(0.4, 0.25), color="white" if v > 2.8 else "ink")
    # to the right: Li and F have the same shells
    c.arrow((2.25, 1.7), (5.85, 1.7), color=MARK, width=2.6)
    shells(c, 1.35, 1.7, 2, 3)
    shells(c, 6.8, 1.7, 2, 9)
    words(c, (4.05, 2.15), "more protons", size="footnotesize", colour=MARK)
    words(c, (1.35, 0.65), "Li", size="footnotesize")
    words(c, (6.8, 0.65), "F", size="footnotesize")
    # upward: I and F
    c.arrow((10.4, 3.7), (10.4, 5.5), color=MARK, width=2.6)
    shells(c, 10.4, 2.4, 5, 53)
    shells(c, 10.4, 6.3, 2, 9)
    words(c, (11.95, 4.6), "fewer shells", size="footnotesize", colour=MARK)
    c.segment((11.12, 3.16), (11.45, 3.3), color="muted", width=0.5)
    words(c, (12.35, 3.35), "shared pair", size="footnotesize")
    words(c, (11.75, 2.4), "I", size="footnotesize")
    words(c, (11.25, 6.3), "F", size="footnotesize")
