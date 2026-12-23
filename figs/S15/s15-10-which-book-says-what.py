"""S15, Chapter 10, fig:lit-which-book-says-what. Four numbers, four states, and where you meet them."""

from _s15 import MARK, page, table
from _s15_10 import words

from chb.figlib import FULL, figure


@figure("s15-10-which-book-says-what", size=(0.95 * FULL, 2.35), kind="drawing",
        alt="A table with four rows. 24.79 L: 25 degrees, 1 bar, this book and lessons in Viet Nam today. 24 L: 20 degrees, 1.013 bar, school exams in England. 22.7 L: 0 degrees, 1 bar, tables for chemists. 22.4 L: 0 degrees, 1.013 bar, older school books.")
def draw(c):
    page(c, 0.95 * FULL, 2.35)
    P = lambda *t: (lambda c, x, y: words(c, x, y + 0.21 * (len(t) - 1), list(t)))
    table(c, 0.3, 5.6, [2.2, 2.5, 2.4, 5.0], [["24.79 L", "25 °C", "1 bar", P("this book, and lessons", "in Viet Nam today")], ["24 L", "20 °C", "1.013 bar", P("school exams in England,", "a rounded number")],
          ["22.7 L", "0 °C", "1 bar", P("new tables for chemists")], ["22.4 L", "0 °C", "1.013 bar", P("older school books")]],
          heads=["one mole", "temperature", "pressure", "where"], high=[1.2, 1.2, 0.95, 0.95], colours=[MARK, None, None, None])
