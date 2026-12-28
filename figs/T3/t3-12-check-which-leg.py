"""T3, Chapter 12, fig:gwr-check-which-leg. Three invented problems, and in each one leg of the table is missing. The answers stand in the solutions."""

from _t3 import GONE, MASS, ROUND, page, words

from chb.figlib import FULL, figure


@figure("t3-12-check-which-leg", size=(FULL, 2.3), kind="drawing",
        alt="Three cards. A: a solvent from 6 firms, there is a substitute, money and dates, and nobody counts what is made. B: "
            "smoke from each chimney and each car of a country, with a substitute, money, dates and counters. C: a gas for one kind "
            "of medicine from 3 firms, with money, dates and books, and no other gas does the job.")
def views(c):
    page(c, FULL, 2.3)
    for k, (name, lines) in enumerate((("A: a solvent", ["6 firms make it.", "A substitute exists.", "Money is there.", "The end is 2035.", "Nobody writes down", "what is made."]),
                                       ("B: a smoke", ["It comes from each", "chimney and car.", "A substitute exists.", "Money is there.", "The end is 2035.", "Each year is counted."]),
                                       ("C: a gas", ["3 firms make it.", "Money is there.", "The end is 2035.", "Each year is counted.", "No other gas can do", "the job yet."]))):
        x = 2.25 + 4.48 * k
        c.rounded_rect(x - 2.08, 0.25, x + 2.08, 5.6, 0.15, color=(MASS, GONE, ROUND)[k], width=1.2)
        words(c, x, 5.05, name, colour=(MASS, GONE, ROUND)[k])
        for i, t in enumerate(lines):
            words(c, x, 4.2 - 0.52 * i - (0.22 if i > (3, 1, 3)[k] else 0), t)
