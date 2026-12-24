"""F7, Chapter 6, fig:chr-summary. Four tools, one table and two tests."""

from _f7 import MIRROR, RIGHT, TURN, page
from _f7_06 import HEAD, KIND, ROWS, box, move, numbers, row, tint

from chb.figlib import FULL, figure

TOOLS = ("ones and signs", "ask $x$, $y$, $z$", ("a row times", "a row of signs"), ("take away", "what is known"))
TESTS = (("two rows:", "the sum is 0"), ("a row with itself:", "the sum is $h$"))


@figure("f7-06-summary-build-a-table", size=(FULL, 2.6), kind="drawing",
        alt="Four blue boxes at the left with the tools: ones and signs, ask x, y, z, a row times a row of signs, take away what is known. An arrow leads to the table of ammonia in the middle. A second arrow leads to two green boxes with the tests: for two rows the sum is 0, for a row with itself the sum is h.")
def summary(c):
    page(c, FULL, 2.6)
    for k, words in enumerate(TOOLS):
        y = 5.3 - 1.27 * k
        box(c, (0.3, y - 0.5), (3.6, y + 0.5), words, color=TURN, fill=tint(TURN, 0.88), size="small")
    for k, words in enumerate(TESTS):
        y = 4.5 - 1.9 * k
        box(c, (10.1, y - 0.6), (13.2, y + 0.6), words, color=RIGHT, fill=tint(RIGHT, 0.88), size="small")
    c.arrow((3.75, 3.4), (4.45, 3.4), width=1.8)
    c.arrow((9.2, 3.4), (9.9, 3.4), width=1.8)
    lines = ROWS["C3v"]
    numbers(c, 5.65, 4.3, list(lines.values()), cell=(1.12, 0.8), side=[row(r) for r in lines], heads=[move(n, k) for k, n in HEAD["C3v"]], head_colours=[KIND[n[0]] for _, n in HEAD["C3v"]])
    c.text((1.95, 6.2), "four tools", color=TURN)
    c.text((11.65, 6.2), "two tests", color=RIGHT)
    c.text((7.0, 6.2), "the table")
    assert MIRROR
