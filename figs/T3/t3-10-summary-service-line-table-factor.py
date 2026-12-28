"""T3, Chapter 10, fig:lca-summary. The four doors, open, with what stands behind each."""

from _t3 import GREY, box, page, words

from chb.figlib import figure


@figure("t3-10-summary-service-line-table-factor", size=(5.3, 3.5), kind="drawing",
        alt="Four rows. Service: one unit for both things, 100 days with a shirt. Line: say what stays outside, to the shop 3.35 or to the end 4.26. Table: each process a column, loops go round until they stand still. Factor: name the table and the year. Below them: the sentence begins with the words with this unit, this line and these factors.")
def fig(c):
    page(c, 5.3, 3.5)
    rows = (("1. service", "one unit for all things that you compare"), ("2. line", "say what is inside and what you left out"), ("3. table", "a column for each process, round and round"), ("4. factor", "kg CO$_2$e for one unit, with source and year"), ("5. lever", "which input could turn the answer over?"))
    for k, (a, b) in enumerate(rows):
        y = 8.2 - 1.3 * k
        box(c, 1.9, y, 3.0, 0.9, a, strong=True)
        box(c, 8.3, y, 9.4, 0.9, b)
        if k:
            c.arrow((1.9, y + 0.8), (1.9, y + 0.48), width=0.9)
    words(c, 6.73, 1.5, ["With this unit, this line and these factors,", "A needs less than B, and one number could change it."])
