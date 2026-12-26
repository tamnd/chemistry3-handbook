"""F7, Chapter 7, fig:apt-which-error. For the check: the results of three learners for one set of ammonia."""

from _f7_07 import AMMONIA, DARK, PAPER, apart, mixed, page, row, square

from chb.figlib import WIDE, figure

LISTS = {"A": (6, 0, 1), "B": (6, 0, 2), "C": (6, 1, 2)}


@figure("f7-07-check-which-error", size=(WIDE, 2.1), kind="drawing",
        alt="Three cards with results for A1, A2 and E. Learner A: 1 and a half, a half, 2. Learner B: 2, 0, 2. Learner C: 2 and a third, a third, 1 and two thirds.")
def learners(c):
    page(c, WIDE, 2.1)
    for k, (name, x) in enumerate(LISTS.items()):
        a = 0.2 + 3.55 * k
        square(c, (a, 0.35), (a + 3.25, 4.95), color=DARK, fill=PAPER, width=1.1)
        c.text((a + 1.62, 4.5), "learner " + name)
        for j, (r, n) in enumerate(zip(AMMONIA, apart("C3v", x), strict=True)):
            y = 3.6 - 1.15 * j
            c.label((a + 1.0, y), row(r), pos="center")
            c.label((a + 2.2, y), mixed(n), pos="center", size="large")
    assert [str(n) for n in apart("C3v", LISTS["A"])] == ["3/2", "1/2", "2"] and [str(n) for n in apart("C3v", LISTS["C"])] == ["7/3", "1/3", "5/3"]
