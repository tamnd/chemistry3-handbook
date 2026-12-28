"""B3, Chapter 3, fig:pkg-twist-to-writhe. A ring of 5250 pairs with Lk = 497 and 500 turns at rest: the missing turns go step by step from the twist to the coil. The moving figure is interactive/twist-becomes-writhe."""

from _b3 import DNA, WRONG, page, tint
from _b3_01 import panel, words
from _b3_03 import MINUS, ring_of, tangle
from chb.figlib import FULL, figure

INKS = (WRONG, "#8E2F63", "#5B3576", DNA)


@figure("b3-03-twist-becomes-writhe", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four pictures of one ring. Open: twist 497 and writhe 0. With one crossing: 498 and minus 1. With two: 499 and minus 2. With three: 500 and minus 3. The sum is 497 in each.")
def twist_to_writhe(c):
    page(c, FULL, 2.35)
    for k, high in enumerate((0.5, 0.55, 0.36, 0.24)):
        x = 1.78 + 3.34 * k
        panel(c, x - 1.6, 0.2, x + 1.6, 5.75)
        marks = tangle(c, [(ring_of(k, 6.4, high), INKS[k])], lambda p, x=x: (x + p[0], 4.45 + p[1]), width=2.8, gap=0.15 if k < 3 else 0.11)
        if [m[-1] for m in marks] != [-1] * k:
            raise ValueError("the coil has a wrong hand")
        words(c, x - 1.35, 2.75, "twist", "right")
        words(c, x + 1.35, 2.75, f"{497 + k}", "left", INKS[k])
        words(c, x - 1.35, 2.15, "writhe", "right")
        words(c, x + 1.35, 2.15, f"$-{k}$" if k else "0", "left", MINUS if k else "ink")
        c.segment((x - 1.35, 1.8), (x + 1.35, 1.8), color=tint(DNA, 0.4), width=0.9)
        words(c, x - 1.35, 1.4, "sum", "right")
        words(c, x + 1.35, 1.4, r"\textbf{497}", "left")
        words(c, x, 0.6, ("strained", "less strained", "almost calm", "at rest")[k], colour="mutedtext")
