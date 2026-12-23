"""O1, Chapter 14, fig:map-expect-test. Three answers with a reason and a test."""

from _o1_14 import grid, page

from chb.figlib import FULL, figure

H = 2.6
ROWS = [["I expect", "because", "I would test it by"],
        ["the turned hand from\n2-iodooctane and iodide", "a pair comes from behind\n(gate 4)", "two clocks: the loss of the hand\nand the exchange of iodine"],
        ["mostly the inner alkene from\n2-bromo-2-methylbutane\nand ethoxide", "it lies lower, and\nthe base is small (gate 5)", "the shares of both alkenes\nin the product"],
        ["bromine on the second\ncarbon atom of propene", "the better cation is there\n(gate 3)", "the shares of both bromides,\nand once more with a\nradical at the start"]]


@figure("o1-14-expect-and-test", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three answers in three columns: I expect, because, I would test it by. First, the turned hand from 2-iodooctane and "
            "iodide, because a pair comes from behind; test: two clocks. Second, mostly the inner alkene from "
            "2-bromo-2-methylbutane and ethoxide, because it lies lower and the base is small; test: the shares of both alkenes. "
            "Third, bromine on the second carbon atom of propene, because the better cation is there; test: the shares of both "
            "bromides, and once more with a radical at the start.")
def expect_and_test(c):
    page(c, FULL, H)
    grid(c, 0.2, 6.4, (4.45, 3.9, 4.75), ROWS, pad=0.5)
