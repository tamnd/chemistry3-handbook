"""F6, Chapter 13, fig:nmt-check-kill. Check question: four cards with proposals for a test."""

from _f6_13 import CREAM, FULL, GREY, WOOD, bold, box, figure, page, say

CARDS = (("1", ["Dissolve it and see", "whether the solution", "is sticky."]), ("2", ["Look for a solvent in", "which the large", "particles fall apart."]), ("3", ["Take away the", "double bonds."]),
         ("4", ["Count the end", "groups and compare", "with the pressure."]))


@figure("f6-13-check-kill", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="Four cards. 1: dissolve it and see whether the solution is sticky. 2: look for a solvent in which the large particles fall apart. 3: take away the double bonds. 4: count the end groups and compare with the pressure. "
            "Under each card are two empty lines, clump and chain.")
def cards(c):
    page(c, FULL, 1.75)
    for k, (n, words) in enumerate(CARDS):
        x = 0.05 + 3.38 * k
        box(c, x, 0.1, x + 3.22, 4.3, WOOD, CREAM, 1.0, r=0.12)
        say(c, x + 0.2, 3.9, bold(f"Card {n}"), pos="right", size="small")
        say(c, x + 0.14, 3.25, words, pos="right")
        for y, w in ((1.25, "clump:"), (0.55, "chain:")):
            say(c, x + 0.2, y, w, pos="right", color=GREY)
            c.segment((x + 1.25, y - 0.15), (x + 3.0, y - 0.15), color=GREY, width=0.7)
