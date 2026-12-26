"""F6, Chapter 12, fig:brd-lab-sheet. The sheet of the data lab: the first line is done, the second one half."""

from _f6_12 import EACH, FULL, SOURCE, figure, grid, page, year_of

assert (round(year_of(), 1), round(year_of(eaten=0.9 * EACH))) == (1930.6, 1940)


@figure("f6-12-lab-wheat-sheet", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A table to fill in. Its columns: the number, a tenth less, the year, a tenth more, the year, how far it moves. The first line has the sum of Crookes, 1930.6. The second line, wheat for one person, has 4.05 and the year 1940, then 4.95 and an empty field. The lines for the bushels from an acre, the new land and the growth are empty.")
def sheet(c):
    page(c, FULL, 2.0)
    done = lambda w: (w, SOURCE)
    blank = [""] * 5
    grid(c, (0.05, 4.4, 6.2, 7.9, 9.75, 11.45, 13.4), 5.0, (0.95, 0.78, 0.78, 0.78, 0.78, 0.78), [
        ["the number", ["a tenth", "less"], "the year", ["a tenth", "more"], "the year", ["it moves", "by"]],
        ["all as Crookes had them", "", done("1930.6"), "", done("1930.6"), done("0 years")],
        ["wheat for one, 4.5 bushels", done("4.05"), done("1940"), done("4.95"), "", ""],
        ["from an acre, 12.7 bushels", *blank], ["new land, 100 million acres", *blank], ["growth, 1.12 percent", *blank],
    ], middle=(1, 2, 3, 4, 5))
