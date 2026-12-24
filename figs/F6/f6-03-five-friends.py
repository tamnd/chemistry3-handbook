"""F6, Chapter 3, fig:scp-friends. The five in the garden and the guest who did not come: chairs with names, no faces."""

from _f6_03 import FULL, GREY, SOURCE, W, WOOD, canvas, chair, figure, say

PEOPLE = (("Themistius", ["four elements,", "after Aristotle"], WOOD), ("Philoponus", ["three principles,", "for the chymists"], WOOD),
          ("Carneades", ["the host;", "doubts both"], SOURCE), ("Eleutherius", ["sides with the", "better reason"], WOOD),
          ("no name", ["the narrator;", "writes it down"], WOOD), ("Leucippus", ["atoms; was not", "to be found"], GREY))


@figure("f6-03-five-friends", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="Six empty chairs in a row with names on them. Themistius: four elements, after Aristotle. Philoponus: three principles, for the chymists. Carneades, the host: doubts both. "
            "Eleutherius: sides with the better reason. No name: the narrator, who writes it down. Leucippus, in grey: atoms, was not to be found.")
def friends(c):
    canvas(c, FULL, 1.65)
    step = (W - 0.2) / 6
    for k, (name, words, colour) in enumerate(PEOPLE):
        x = 0.1 + (k + 0.5) * step
        chair(c, x, 1.55, 1.1, colour)
        say(c, x, 1.15, r"\textbf{" + name + "}", color=colour if colour != WOOD else "ink")
        say(c, x, 0.68, words)
