"""F7, Chapter 7, fig:apt-summary. From a list of characters to its parts, with the two tests."""

from _f7_07 import AMMONIA, DARK, PAPER, RIGHT, ROWS, TURN, apart, hook, page, row, square, three, tint

from chb.figlib import FULL, figure


@figure("f7-07-summary-take-apart", size=(FULL, 2.6), kind="drawing",
        alt="A card with the list 12, 0, 2 for the classes of ammonia. An arrow leads through the formula, the sum over all moves of the set times the row, divided by h, to 3 A1 + A2 + 4 E. Test 1: are the results whole and not negative? Test 2: an arrow leads back, and the parts add up to the list again.")
def summary(c):
    page(c, FULL, 2.6)
    x = (12, 0, 2)
    n = [int(v) for v in apart("C3v", x)]
    back = tuple(sum(k * ROWS["C3v"][r][j] for k, r in zip(n, AMMONIA, strict=True)) for j in range(3))
    assert back == x
    square(c, (0.15, 2.95), (3.65, 5.35), color=DARK, fill=PAPER, width=1.1)
    three(c, 0.25, 4.35, x, cell=(1.1, 0.7), size="large")
    c.text((1.9, 6.0), "the list")
    c.arrow((3.75, 4.15), (4.75, 4.15), color="muted", width=1.6)
    square(c, (4.85, 2.95), (8.95, 5.35), color=TURN, fill=tint(TURN, 0.9), width=1.1)
    c.label((6.9, 4.15), r"n_i = \frac1h\sum_R \chi(R)\,\chi_i(R)", pos="center")
    c.text((6.9, 6.0), "once for each row")
    c.arrow((9.05, 4.15), (10.05, 4.15), color="muted", width=1.6)
    square(c, (10.15, 2.95), (13.3, 5.35), color=DARK, fill=PAPER, width=1.1)
    for k, (m, r) in enumerate(zip(n, AMMONIA, strict=True)):
        c.label((11.72, 4.85 - 0.7 * k), ("" if k == 0 else "+") + (str(m) if m > 1 else "") + row(r), pos="center")
    c.text((11.72, 6.0), "the parts")
    c.path([(11.0, 2.85), (11.0, 1.05), (1.9, 1.05), (1.9, 2.8)], color=RIGHT, width=1.6, arrow="->")
    hook(c, (3.0, 1.55), 0.18)
    c.text((3.35, 1.55), "Test 2: do the parts add up to the list again?", pos="right", gap=0, size="small")
    hook(c, (3.0, 0.4), 0.18)
    c.text((3.35, 0.4), "Test 1: is each number whole, and none negative?", pos="right", gap=0, size="small")
