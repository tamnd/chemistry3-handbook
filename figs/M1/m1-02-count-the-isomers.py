"""M1, Chapter 2, fig:gnt-problem-places. The first places of a chain of a thousand, each with one of twenty pieces."""

from _m1_02 import CHAIN, FULL, GREY, bold, figure, page, random, rect, say, tint

NAMES = "Gly Ala Ser Val Leu Lys Glu Phe Tyr Asp".split()
INKS = ["#1D4ED8", "#B45309", "#0F6868", "#86198F", "#6B7280"]


@figure("m1-02-count-the-isomers", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A row of nine boxes with the numbers 1 to 8 and 1000. Boxes 1 to 8 hold short names such as Gly, Ala and Leu, and one of them has a list below it that says: 20 pieces to choose from. Dots stand between box 8 and box 1000.")
def count(c):
    page(c, FULL, 1.75)
    names = random.Random(20).sample(NAMES, 9)
    for k in range(9):
        x = 0.35 + 1.32 * k + (0.95 if k == 8 else 0)
        ink = INKS[k % 5]
        rect(c, x, 2.35, x + 1.14, 3.35, ink, tint(ink, 0.85), 1.2)
        say(c, x + 0.57, 2.85, bold(names[k]), color=ink, size="small")
        say(c, x + 0.57, 3.75, "1000" if k == 8 else str(k + 1), color=GREY)
        if k < 7:
            c.segment((x + 1.14, 2.85), (x + 1.32, 2.85), color="ink", width=1.8)
    say(c, 11.28, 2.85, "$\\cdots$", size="small")
    c.segment((3.56, 2.3), (3.56, 1.5), color=GREY, width=1.0)
    say(c, 3.56, 1.15, "20 pieces to choose from, in this place and in each other one", color=CHAIN, pos="right" if False else "center")
    say(c, 6.73, 0.45, "20 ways for the first place, 20 for the second, 20 for the third", color=GREY)
