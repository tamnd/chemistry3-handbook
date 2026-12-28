"""T4, Chapter 5: acid and rest after each round"""

from _t4_05 import BROWN, figure, FULL, kept, NITROGEN, page, plot, rect, says, tint, words

H = 2.7


@figure("t4-05-rounds-in-water", size=(FULL, H), kind="graph", aspect="auto",
        alt="Six bars of a hundred nitrogen atoms, for zero to five rounds. The part that is still gas is 100, 33.3, 11.1, 3.7, 1.2 and 0.4 of 100. The rest is acid.")
def f(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.7, 9.7, 5.85), (-0.6, 5.6), (0, 100), (0, 1, 2, 3, 4, 5), (0, 25, 50, 75, 100), "rounds in the tower", "of 100 nitrogen atoms")
    for n in range(6):
        left = 100 * kept(n)
        rect(c, *at(n - 0.32, 0), *at(n + 0.32, 100 - left), colour=NITROGEN, width=0.9, fill=tint(NITROGEN, 0.5))
        rect(c, *at(n - 0.32, 100 - left), *at(n + 0.32, 100), colour=BROWN, width=0.9, fill=tint(BROWN, 0.45))
    words(c, 10.1, 5.4, "still gas", pos="right", colour=BROWN)
    words(c, 11.5, 4.9, "after", pos="left", colour="mutedtext")
    for n in range(1, 6):
        words(c, 11.3, 4.9 - 0.42 * n, str(n), pos="left")
        words(c, 13.1, 4.9 - 0.42 * n, f"{100 * kept(n):.1f}", pos="left", colour=BROWN)
    words(c, 13.1, 4.9, "left", pos="left", colour="mutedtext")
    words(c, 10.1, 2.1, "acid", pos="right", colour=NITROGEN)
    says(c, 13.3, 0.3, "computed: a third is left each time")
