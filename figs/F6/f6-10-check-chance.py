"""F6, Chapter 10, fig:dye-check-chance. Check question: five facts and three boxes."""

from _f6_10 import FULL, GREY, INK, SLIP, SOFT, SOURCE, TODAY, bold, box, figure, page, say, tint

FACTS = (("a", ["a violet in", "the black"]), ("b", ["again, with", "a simpler one"]), ("c", ["stained silk", "in the light"]), ("d", ["Church says", "``go on''"]), ("e", ["the father", "builds a works"]))


@figure("f6-10-check-chance", size=(FULL, 1.9), aspect="auto", kind="story",
        alt="Above, five cards with letters: a, a violet in the black; b, again with a simpler substance; c, stained silk in the light; d, Church says go on; e, the father builds a works. Below, three empty boxes: chance, skill, help.")
def chance(c):
    page(c, FULL, 1.9)
    for k, (letter, words) in enumerate(FACTS):
        x = 0.05 + 2.7 * k
        box(c, x, 2.65, x + 2.5, 4.75, SOFT, "#FAFAF7", 1.0)
        say(c, x + 1.25, 4.35, bold(f"({letter})"), color=INK, size="small")
        say(c, x + 1.25, 3.7, words)
    for k, (name, colour) in enumerate((("chance", SLIP), ("skill", SOURCE), ("help", TODAY))):
        x = 0.35 + 4.4 * k
        c.path([(x, 2.0), (x, 0.2), (x + 3.9, 0.2), (x + 3.9, 2.0)], color=colour, width=2.0)
        c.polygon([(x + 0.04, 0.24), (x + 3.86, 0.24), (x + 3.86, 1.5), (x + 0.04, 1.5)], color=None, fill=tint(colour, 0.92))
        say(c, x + 1.95, 0.55, bold(name), color=colour, size="small")
        say(c, x + 1.95, 1.2, "?", color=GREY, size="normalsize")
