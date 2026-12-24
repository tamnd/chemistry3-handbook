"""F7, Chapter 7, fig:apt-check-apart. For the check: two sets of characters for ammonia."""

from _f7_07 import DARK, PAPER, apart, page, square, three

from chb.figlib import WIDE, figure

SETS = {"a": (4, 1, 0), "b": (3, 0, 1)}


@figure("f7-07-check-take-apart", size=(WIDE, 1.5), kind="drawing",
        alt="Two cards. Card a has the numbers 4, 1, 0 for E, two C3 and three sigma v. Card b has the numbers 3, 0, 1.")
def check(c):
    page(c, WIDE, 1.5)
    assert [int(n) for n in apart("C3v", SETS["a"])] == [1, 1, 1] and [int(n) for n in apart("C3v", SETS["b"])] == [1, 0, 1]
    for k, (name, x) in enumerate(SETS.items()):
        a = 0.4 + 5.3 * k
        square(c, (a, 0.4), (a + 4.7, 3.35), color=DARK, fill=PAPER, width=1.1)
        c.text((a + 0.4, 2.9), name)
        three(c, a + 0.7, 1.9, x, cell=(1.1, 0.8), size="large")
