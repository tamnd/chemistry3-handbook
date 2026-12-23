"""S13, Chapter 11, fig:fam-summary-three-families. Three columns of the table with one sentence for each."""

from _s13 import page
from _s13_11 import ALKALI, GAS, HALOGEN, NOBLE, SALT, SOFT, tint

from chb.figlib import FULL, figure

THREE = ((SOFT, "alkali metals", "group 1", ALKALI, ("one outer electron,", "and it is cheap", "", "down the column:", "faster with water")),
         (SALT, "halogens", "group 17", HALOGEN, ("one short of eight,", "so they take one", "", "up the column:", "take from those below")),
         (GAS, "noble gases", "group 18", NOBLE, ("eight outer electrons", "(helium two), single atoms", "", "down the column:", "heavier, boil hotter")))


@figure("s13-11-summary-three-families", size=(FULL, 2.35), kind="periodic-table",
        alt="Three columns of cards. Alkali metals, group 1: Li, Na, K, Rb, Cs; one outer electron, and it is cheap; faster with water down the column. Halogens, group 17: F, Cl, Br, I; one short of eight, so they take "
            "one; up the column they take from those below. Noble gases, group 18: He, Ne, Ar, Kr, Xe, Rn; eight outer electrons, helium two, single atoms; heavier and boiling hotter down the column.")
def three(c):
    page(c, FULL, 2.35)
    for k, (colour, name, group, members, words) in enumerate(THREE):
        x = 0.3 + (0.0, 4.35, 9.0)[k]
        c.text((x, 5.55), name, pos="right", gap=0, color=colour)
        c.text((x + 2.6, 5.55), group, pos="right", gap=0, size="footnotesize", color="mutedtext")
        for j, s in enumerate(members):
            y = 4.4 - 0.72 * (j + (0 if s == "He" or k == 2 else 1))
            c.path([(x, y), (x + 0.8, y), (x + 0.8, y + 0.72), (x, y + 0.72)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.75))
            c.label((x + 0.4, y + 0.36), rf"\mathrm{{{s}}}", pos="center", size="footnotesize")
        for j, line in enumerate(words):
            if line:
                c.text((x + 1.05, 4.0 - 0.52 * j), line, pos="right", gap=0, size="footnotesize")
