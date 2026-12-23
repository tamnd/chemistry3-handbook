"""F6, Chapter 5, fig:tpo-check-close. An invented balance sheet for the check on sums that close."""

from _f6_05 import CREAM, INK, WOOD, box, figure, page, say


@figure("f6-05-check-close-the-sum", size=(4.5, 1.9), aspect="auto", kind="drawing",
        alt="A sheet of paper with a table. Red powder before: 60 grains. Metal after: 55 and a half grains. Gas: 4 and a half "
            "grains. Metal and gas together: 60 grains. Under a line: volume of the gas 6 cubic inches.")
def check_close_the_sum(c):
    page(c, 4.5, 1.9)
    box(c, 0.6, 0.15, 10.8, 4.7, CREAM, WOOD, 1.0)
    rows = (("red powder before", "60", "grains"), ("metal after", r"55\,\textonehalf", "grains"), ("gas", r"4\,\textonehalf", "grains"), ("metal and gas together", "60", "grains"),
            ("volume of the gas", "6", "cubic inches"))
    for k, (what, n, unit) in enumerate(rows):
        y = 4.2 - 0.72 * k - (0.22 if k == 4 else 0)
        say(c, 1.1, y, what, pos="right", size="small")
        say(c, 7.9, y, n, pos="left", size="small")
        say(c, 8.15, y, unit, pos="right", size="small")
    c.segment((1.0, 2.42), (10.4, 2.42), color=INK, width=0.7)
    c.segment((1.0, 1.58), (10.4, 1.58), color=INK, width=0.7)
    c.segment((1.0, 1.51), (10.4, 1.51), color=INK, width=0.7)
