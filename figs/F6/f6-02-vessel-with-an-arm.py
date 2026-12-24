"""F6, Chapter 2, fig:alc-arm. An old still with one arm. Left the names of today, right the Greek names beside the drawings of the
manuscripts (Berthelot and Ruelle 1887, pages 27, 134 and 139)."""

from _f6_02 import FULL, GREY, SOURCE, figure, page, say, still

LEFT = (("head", "head", 5.45), ("pot", "pot", 4.05), ("furnace", "furnace", 2.65), ("fire", "fire", 1.25))
RIGHT = (("head right", ["phiale, a cup;", "for the lid of a pot also ambix"], 6.05), ("pot right", "lopas", 4.75), ("arm", "solen, a tube", 3.95),
         ("flask", "bikos, a jar", 2.55), ("fire", "phota, fires", 1.05))


@figure("f6-02-vessel-with-an-arm", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="An old still. A pot sits in a furnace of bricks over a fire, a copper head sits on the pot, and an arm leads down to a flask on a block. Left the names of today: head, pot, furnace, fire. "
            "Right the Greek names: phiale for the head, ambix for the lid of a pot, lopas for the pot, solen for the arm, bikos for the flask, phota for the fire.")
def arm(c):
    page(c, FULL, 2.75)
    at = still(c, 4.4, 0.55, 1.35)
    say(c, 0.15, 6.55, "today", pos="right", color=GREY)
    say(c, 9.75, 6.7, "in Greek", pos="right", color=GREY)
    for part, words, y in LEFT:
        say(c, 0.15, y, words, pos="right")
        q = at[part]
        c.segment((1.55, y), q, color=GREY, width=0.8)
        c.circle(q, 0.05, color=GREY, fill=GREY, width=0.3)
    for part, words, y in RIGHT:
        say(c, 9.75, y, words, pos="right", color=SOURCE)
        if part != "fire":
            q = at[part]
            c.segment((9.6, y), q, color=SOURCE, width=0.8)
            c.circle(q, 0.05, color=SOURCE, fill=SOURCE, width=0.3)
