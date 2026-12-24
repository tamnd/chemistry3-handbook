"""O2, Chapter 12, fig:amn-check-find. Quinine with its two nitrogen atoms marked by letters."""

from _o2_12 import PAIR, mole, page, tag

from chb.figlib import FULL, figure

H = 2.6


@figure("o2-12-check-find-the-base", size=(FULL, H), aspect="auto", kind="structure",
        alt="The skeletal formula of quinine. The nitrogen atom in the flat double ring has the letter A. The nitrogen atom in the cage, with three single bonds to carbon, has the letter B.")
def find(c):
    page(c, FULL, H)
    d = mole(c, "quinine", 6.73, 3.3, 1.0, color="ink")
    for n, letter, dx, dy in ((7, "A", 0.55, 0.3), (17, "B", -0.45, -0.42)):
        x, y = d.atom(n)
        tag(c, x + dx, y + dy, letter, PAIR)
