"""M1, Chapter 11, fig:tac-error-impure. A wrong thought: atactic means impure. Left: one substance whose chains have no pattern. Right: a mixture of two substances."""

from _m1_11 import THREE, comb, cross, hook, page, panel, words
from chb.figlib import FULL, figure


@figure("m1-11-error-atactic-is-impure", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Two boxes. Left, with a green hook: four chains, all of the same units, with groups on both sides. Right, with a red cross: two chains with groups on one side between chains of open squares.")
def error_atactic_is_impure(c):
    page(c, FULL, 2.5)
    panel(c, 0.15, 1.0, 6.45, 5.6, k=0.97)
    panel(c, 7.0, 1.0, 13.3, 5.6, k=0.97)
    for y, word in ((4.75, "uduududdu"), (3.7, "dduudduud"), (2.65, "uuduudddu"), (1.6, "duduuddud")):
        comb(c, 0.95, y, word, step=0.57, high=0.27, r=0.09)
    for y in (4.75, 2.65):
        comb(c, 7.8, y, "uuuuuuuuu", step=0.57, high=0.27, r=0.09)
    for y in (3.7, 1.6):
        c.segment((7.5, y), (12.7, y), color="ink", width=1.4)
        for k in range(9):
            x = 7.8 + 0.57 * k
            c.polygon([(x - 0.12, y - 0.12), (x + 0.12, y - 0.12), (x + 0.12, y + 0.12), (x - 0.12, y + 0.12)], fill="white", color=THREE, width=1.2)
    hook(c, 0.45, 0.45)
    words(c, 0.85, 0.45, "atactic: one substance, no pattern", pos="right")
    cross(c, 7.3, 0.45)
    words(c, 7.7, 0.45, "impure: two substances", pos="right")
