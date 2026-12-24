"""F6, Chapter 5, fig:tpo-check-which. Five cards about five substances for the check on the rule of the last point."""

from _f6_05 import CREAM, FULL, SOURCE, WOOD, box, figure, page, say


@figure("f6-05-check-which-stay", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Five cards. A: many have tried, nobody has divided it. B: one has divided it, and others have done it again. C: nobody "
            "has divided it, nobody has weighed it. D: somebody suspects that it is a compound. E: left out as evidently compound, "
            "nobody has divided it.")
def check_which_stay(c):
    page(c, FULL, 1.95)
    cards = (["Many have", "tried. Nobody", "has divided it."], ["One has", "divided it, and", "others have", "done it again."], ["Nobody has", "divided it.", "Nobody has", "weighed it."],
             ["Somebody", "suspects that", "it is a", "compound."], ["Left out as", "``evidently", "compound''.", "Nobody has", "divided it."])
    for k, lines in enumerate(cards):
        x = 0.1 + 2.67 * k
        box(c, x, 0.25, x + 2.55, 4.7, CREAM, WOOD, 1.0)
        say(c, x + 1.27, 4.2, rf"\textbf{{{'ABCDE'[k]}}}", color=SOURCE, size="large")
        c.segment((x + 0.25, 3.72), (x + 2.3, 3.72), color=WOOD, width=0.6)
        say(c, x + 1.27, 3.2, lines, lead=0.52)
