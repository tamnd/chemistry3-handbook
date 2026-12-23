"""S14, Chapter 12, fig:des-check-formula. Six formulas for the check question."""

from _s14_12 import PAPER, page, tex

from chb.figlib import FULL, figure


@figure("s14-12-check-formula", size=(FULL, 0.95), kind="drawing",
        alt="Six cards, each with a formula and an empty line under it: BaO, PCl3, Ag, C, TiCl4 and NH4NO3.")
def check(c):
    page(c, FULL, 0.95)
    for k, name in enumerate(("BaO", "PCl3", "Ag", "C", "TiCl4", "NH4NO3")):
        x = 0.1 + 2.23 * k
        c.rounded_rect(x, 0.15, x + 2.05, 2.25, 0.1, color="muted", width=0.9, fill=PAPER)
        c.label((x + 1.02, 1.55), tex(name), pos="center")
        c.segment((x + 0.3, 0.6), (x + 1.75, 0.6), color="muted", width=0.7)
