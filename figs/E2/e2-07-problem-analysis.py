"""E2, Chapter 7: an invented sheet of a laboratory with the analysis of a bottled water, in which one row is wrong."""

from _e2_07 import FULL, STUFF, card, figure, page, table, words

H = 2.75


@figure("e2-07-problem-analysis", size=(FULL, H), kind="drawing",
        alt="A sheet of paper with two blocks of a table, in milligrams in a litre. Plus ions: calcium 60.1, magnesium 12.2, sodium 23.0, potassium 3.9. Minus ions: hydrogencarbonate 24.4, sulfate 28.8, chloride 17.7. Under it: invented, one row is wrong.")
def draw(c):
    page(c, FULL, H)
    card(c, 0.6, 0.1, 12.86, 6.8)
    words(c, 6.73, 6.25, "Analysis of a bottled water, milligrams in a litre")
    c.segment((1.0, 5.8), (12.46, 5.8), width=0.8)
    for x0, name, cells in ((1.0, "plus ions", (("calcium", "60.1"), ("magnesium", "12.2"), ("sodium", "23.0"), ("potassium", "3.9"))),
                            (7.0, "minus ions", (("hydrogencarbonate", "24.4"), ("sulfate", "28.8"), ("chloride", "17.7")))):
        table(c, (x0 + 0.15, x0 + 5.1), 5.2, 0.75, cells, head=(name, "mg/L"), right=(1,), x1=(x0, x0 + 5.3))
    words(c, 6.73, 0.75, "Invented. One row is wrong.", STUFF)
