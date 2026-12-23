"""Q1, Chapter 10, fig:ion-stories. Four facts of the chapter and what each of the two stories makes of them."""

from _q1_10 import FULL, INK, KINETIC, POTENTIAL, SQUARE, figure, page, text, tint

H = 3.5
ROWS = ((("The density in the", "middle grows."), ("The glue: both nuclei", "pull at this charge."), ("The price: the charge", "climbs away from the", "nuclei.")),
        (("On the way in, only", "the kinetic energy", "falls."), ("A small thing, far from", "the best distance."), ("The beginning of the", "bond: more room for", "the electron.")),
        (("At the best place the", "potential energy is the", "one that is lower."), ("Here is the cause. The", "virial theorem says so."), ("An answer to the gain:", "both atoms shrink.")),
        (("Between two carbon", "atoms the first step", "costs kinetic energy."), ("Hydrogen was a special", "case."), ("Other cuts still show", "a kinetic gain.")))


@figure("q1-10-two-stories", size=(FULL, H), kind="drawing",
        alt="A table with four rows. Columns: a fact, the story of the pull, the story of the sharing. Density in the middle grows: the glue, or the price. Only the kinetic energy falls on the way in: a small thing, or the beginning of the bond. The potential energy is lower at the best place: the cause, or an answer. The first step between carbon atoms costs kinetic energy: hydrogen was a special case, or other cuts still show a gain.")
def stories(c):
    page(c, FULL, H)
    x, w = (0.15, 4.6, 9.05), 4.25
    for a, words, col in zip(x, ("a fact", "the story of the pull", "the story of the sharing"), (INK, POTENTIAL, KINETIC), strict=True):
        c.path([(a, 7.95), (a + w, 7.95), (a + w, 8.7), (a, 8.7)], closed=True, color=None, fill=tint(col, 0.8))
        text(c, a + w / 2, 8.32, words, col, gap=0, size="small")
    for i, row in enumerate(ROWS):
        top = 7.75 - 1.93 * i
        for a, cell in zip(x, row, strict=True):
            y = top - 0.9 + 0.21 * (len(cell) - 1)
            for j, words in enumerate(cell):
                text(c, a + 0.12, y - 0.43 * j, words, pos="right", gap=0)
        if i:
            c.segment((x[0], top + 0.02), (x[2] + w, top + 0.02), color="light", width=0.8)
    assert SQUARE
