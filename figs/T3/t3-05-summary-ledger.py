"""T3, Chapter 5, fig:cbr-summary. Five lines of the ledger and the numbers behind each."""

from _t3 import GREY, MASS, ROUND, box, link, page, words

from chb.figlib import figure


@figure("t3-05-summary-ledger", size=(5.3, 2.6), kind="story",
     alt="Five boxes in a row with a question each: what is left of it, how many turns, what past, how many mistakes, which way out. Under each a box with the numbers: the partner, molar masses; the turns of a life; rock and coat; selectivity and solvent; filter, parts in a million, the way back.")
def summary(c):
    page(c, 5.3, 2.6)
    up = (["What is", "left of it?"], ["How many", "turns?"], ["What past", "has it?"], ["How many", "mistakes?"], ["Which", "way out?"])
    low = (["the partner,", "from the", "formula"], ["product per", "metal, for", "a whole life"], ["rock, heat", "and coat for", "one gram"], ["selectivity,", "and solvent", "to clean"], ["filter, parts", "in a million,", "fillings"])
    for i in range(5):
        x = 1.5 + 2.62 * i
        a = box(c, x, 4.9, 2.4, 1.4, up[i], ROUND if i else MASS, strong=True, line=0.5)
        b = box(c, x, 1.9, 2.4, 1.9, low[i], GREY, line=0.5)
        link(c, a, b)
    words(c, 1.5, 6.1, "a reagent", colour=MASS)
    words(c, 1.5 + 2.62 * 2.5, 6.1, "a catalyst", colour=ROUND)
    c.segment((2.9, 6.1), (6.9, 6.1), color=ROUND, width=0.9)
    c.segment((9.2, 6.1), (13.2, 6.1), color=ROUND, width=0.9)
