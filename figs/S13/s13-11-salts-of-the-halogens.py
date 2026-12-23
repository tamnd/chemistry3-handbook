"""S13, Chapter 11, fig:fam-salts-of-the-halogens. Four salts of sodium with one pattern."""

from _s13 import page
from _s13_11 import HALOGEN, ball

from chb.figlib import FULL, figure

WORDS = {"F": "sodium fluoride", "Cl": "sodium chloride", "Br": "sodium bromide", "I": "sodium iodide"}


@figure("s13-11-salts-of-the-halogens", size=(FULL, 2.0), kind="particles",
        alt="Four squares of sixteen balls, four in each row. In each square sodium ions with the charge plus and the ions of one halogen with the charge minus take turns, so that each ion has "
            "only ions of the other kind beside it. The halogens are fluorine, chlorine, bromine and iodine.")
def salts(c):
    page(c, FULL, 2.0)
    for k, s in enumerate(HALOGEN):
        x0 = 0.65 + 3.4 * k
        for i in range(4):
            for j in range(4):
                plus = (i + j) % 2 == 0
                ball(c, x0 + 0.74 * i, 2.0 + 0.74 * j, "Na" if plus else s, 0.37, charge="+" if plus else "-", size="tiny")
        c.label((x0 + 1.11, 1.15), rf"\mathrm{{Na{s}}}", pos="center")
        c.text((x0 + 1.11, 0.6), WORDS[s], pos="center", size="footnotesize", color="mutedtext")
