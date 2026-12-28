"""Q2, Chapter 12, fig:err-which-number. Three people with three questions about one list of errors."""
from _q2_12 import FULL, INK, STRUT, box, card, figure, lines, page, pl


@figure("q2-12-check-which-number", size=(FULL, 2.6), kind="drawing",
        alt="Three stick persons, each with a question in a box. The first adds up the energies of 500 molecules. The second has one new molecule and must not be far off. The third reads which of two methods is usually nearer.")
def chart(c):
    page(c, FULL, 2.6)
    who = (("A", "I add up the energies", "of 500 molecules.", "How far is the sum off?"),
           ("B", "I have one new molecule.", "What is the largest error", "that I must expect?"),
           ("C", "I use the method", "every day. How large is", "an error most of the time?"))
    for i, (n, *words) in enumerate(who):
        x = 0.1 + 4.5 * i
        card(c, x, 3.4, x + 4.26, 6.4, color="muted")
        lines(c, x + 2.13, 5.35, *words, step=0.55)
        lines(c, x + 0.35, 6.05, n, color="muted")
        c.segment((x + 2.13, 3.4), (x + 2.13, 2.9), color="muted", width=0.8)
        pl.person(c, (x + 2.13, 0.3), 2.4, arm=-50)
