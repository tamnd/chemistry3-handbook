"""F1, Chapter 11, fig:cha-same-choice. Two crosses on four places: twelve ways to put them, six choices."""

from itertools import combinations, permutations

from _f1_11 import HEAVY, LIGHT, ways

from chb.figlib import FULL, figure, tint


def row(c, x, y, marks):
    """Four places in a row. `marks` says which number stands on which place."""
    for i in range(4):
        on = i in marks
        c.circle((x + 0.62 * i, y), 0.25, fill=tint(HEAVY, 0.55) if on else tint(LIGHT, 0.75), color=HEAVY if on else LIGHT, width=0.8)
        if on and marks[i]:
            c.text((x + 0.62 * i, y), marks[i], pos="center", size="footnotesize")


@figure("f1-11-same-choice", size=(FULL, 2.6), kind="drawing",
        alt="Six lines. Each has two rows of four places with the numbers 1 and 2 on two of the places, once in one order and once in the "
            "other. An arrow leads to a third row, where the same two places are coloured and have no numbers. So twelve ways "
            "to put two marks one after the other give six choices.")
def same_choice(c):
    choices = list(combinations(range(4), 2))
    assert len(list(permutations(range(4), 2))) == 12 and len(choices) == 6 == ways(4, 2)
    for i, (a, b) in enumerate(choices):
        y = -0.85 * i
        row(c, 0, y, {a: "1", b: "2"})
        row(c, 3.6, y, {a: "2", b: "1"})
        c.arrow((6.2, y), (7.9, y), color="muted", width=1.0)
        row(c, 8.7, y, {a: "", b: ""})
    c.text((2.75, 0.8), "12 ways, one mark after the other", pos="center")
    c.text((9.65, 0.8), "6 choices", pos="center")
