"""O2, Chapter 7, fig:ald-why. The same OH group in butan-2-ol and in the enolate of 3-hydroxybutanal."""

from _o2_07 import FULL, GIVE, TAKE, WRONG, chain, cross, figure, hook, page, panel, piece, say, step

H = 1.85
M = step("aldol-loses-water-in-base")


@figure("o2-07-why-oh-may-leave-here", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two fields. Left butan-2-ol with its OH group and no arrow at all: nobody pushes, and OH stays, with a cross. Right the enolate of 3-hydroxybutanal: a curved arrow from the pair of O minus, one from the C=C to the bond between alpha and beta, and one from the C-O bond to the OH group: the enolate pushes, and hydroxide leaves, with a hook.")
def why(c):
    page(c, FULL, H)
    panel(c, 0.05, 0.05, 6.65, 4.65)
    panel(c, 6.8, 0.05, 13.41, 4.65)
    chain(c, "C C(O) C C", 3.35, 2.95, 0.9, shade=False)
    piece(c, M, 2, 10.1, 2.95, shade=[(GIVE, 4, 5), (TAKE, 8, 9)], bond=0.9, letters=(5,))
    for x, name, words, colour in ((3.35, "butan-2-ol", "nobody pushes: OH stays", WRONG), (10.1, "an enolate", "it pushes: hydroxide leaves", None)):
        say(c, x, 1.05, name)
        say(c, x + 0.25, 0.5, words, "mutedtext")
        (cross if colour else hook)(c, x - 2.6, 0.5)
