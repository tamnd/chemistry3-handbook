"""Q2, Chapter 13, fig:aga-stamp. A stamp with a missing letter prints the same mistake each time."""
from _q2_13 import BAD, FORCE, FULL, INK, STRUT, figure, file, lines, page, tint


@figure("q2-13-error-repeatable-is-right", size=(FULL, 1.9), kind="drawing",
        alt="On the left a stamp with a handle. On the right a sheet with six prints of the word WELCOM, all equal and all without the last E. Under the sheet: six times the same, six times wrong.")
def chart(c):
    page(c, FULL, 1.9)
    c.path([(1.0, 1.2), (4.0, 1.2), (4.0, 2.0), (1.0, 2.0)], closed=True, color=FORCE, fill=tint(FORCE, 0.75), width=1.1)
    c.path([(2.2, 2.0), (2.8, 2.0), (2.75, 3.2), (2.25, 3.2)], closed=True, color=FORCE, fill=tint(FORCE, 0.75), width=1.1)
    c.circle((2.5, 3.6), 0.5, color=FORCE, fill=tint(FORCE, 0.6), width=1.1)
    lines(c, 2.5, 0.65, "one stamp", color=FORCE)
    file(c, 5.2, 1.0, 13.2, 4.6, color=INK)
    for k in range(6):
        x, y = 6.65 + 2.55 * (k % 3), 3.6 - 1.45 * (k // 3)
        c.path([(x - 1.1, y - 0.4), (x + 1.1, y - 0.4), (x + 1.1, y + 0.4), (x - 1.1, y + 0.4)], closed=True, color=BAD, width=1.0)
        c.text((x, y), STRUT + r"\textbf{WELCOM}", color=BAD)
    lines(c, 9.2, 0.45, "six times the same, six times wrong")
