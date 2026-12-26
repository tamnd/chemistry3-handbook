"""F7, Chapter 7, fig:apt-three-errors. The twelve arrows of ammonia, taken apart once without an error and three times with one."""

from _f7_07 import AMMONIA, MIRROR, RIGHT, SAME, TURN, WRONG, apart, mixed, page, row, square, tint

from chb.figlib import FULL, figure

LINES = (("no error", (12, 0, 2), True), ("a class is counted once", (12, 0, 2), False), ("an atom is forgotten", (12, 0, 1), True), ("a turn gets 1", (12, 1, 2), True))


@figure("f7-07-three-errors", size=(FULL, 2.2), kind="drawing",
        alt="Four lines with a list and its results for A1, A2 and E. No error: 12, 0, 2 gives 3, 1, 4, on green. A class is counted once: 2 and a third, 1 and two thirds, 4. An atom is forgotten: 12, 0, 1 gives 2 and a half, 1 and a half, 4. A turn gets 1: 12, 1, 2 gives 3 and a third, 1 and a third, 3 and two thirds.")
def errors(c):
    page(c, FULL, 2.2)
    top, h = 4.55, 0.98
    for k, (word, color) in enumerate((("E", SAME), ("2C_3", TURN), (r"3\sigma_\mathrm{v}", MIRROR))):
        c.label((5.3 + 1.05 * k, top + 0.42), word, pos="center", color=color)
    for k, r in enumerate(AMMONIA):
        c.label((9.6 + 1.4 * k, top + 0.42), row(r), pos="center")
    square(c, (0.1, top - h + 0.08), (13.35, top - 0.06), color=RIGHT, fill=tint(RIGHT, 0.86), width=1.0)
    for i, (word, x, weigh) in enumerate(LINES):
        y = top - (i + 0.5) * h
        c.text((0.35, y), word, pos="right", gap=0)
        for k, v in enumerate(x):
            odd = v != LINES[0][1][k]
            c.label((5.3 + 1.05 * k, y), str(v), pos="center", color=WRONG if odd else "ink")
            if odd:
                c.circle((5.3 + 1.05 * k, y), 0.33, color=WRONG, width=1.3)
        c.arrow((7.95, y), (8.75, y), color="muted", width=1.1)
        for k, n in enumerate(apart("C3v", x, weigh)):
            c.label((9.6 + 1.4 * k, y), mixed(n), pos="center", size="large", color="ink" if n.denominator == 1 else WRONG)
    assert [mixed(n) for n in apart("C3v", (12, 0, 1))] == [r"2\tfrac{1}{2}", r"1\tfrac{1}{2}", "4"]
