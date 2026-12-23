"""Q1, Chapter 5, fig:hat-check-lines. Four jumps a to d between the levels of hydrogen, for the first question."""

from _q1_05 import INK, KINETIC, RY, TOTAL, WIDE, page, text

from chb.figlib import figure

H = 2.7
LOW, HIGH = -14.0, 0.0


def at(n):
    return 0.6 + 5.8 * (-RY / n ** 2 - LOW) / (HIGH - LOW)


@figure("q1-05-check-lines", size=(WIDE, H), kind="energy-profile",
        alt="Four levels, 1 to 4, that crowd upward. Arrow a goes from 4 to 2, arrow b from 3 to 2, arrow c from 4 to 3, and arrow d from 2 to 1.")
def jumps(c):
    page(c, WIDE, H)
    for n in (1, 2, 3, 4):
        c.segment((1.6, at(n)), (9.2, at(n)), color=TOTAL, width=1.6)
        text(c, 1.5, at(n) + (0.12 if n == 4 else -0.12 if n == 3 else 0), f"$n = {n}$", INK, "left", gap=0)
    for name, a, b, x in (("a", 4, 2, 2.9), ("b", 3, 2, 4.5), ("c", 4, 3, 6.1), ("d", 2, 1, 7.7)):
        c.arrow((x, at(a)), (x, at(b) + 0.03), color=KINETIC, width=1.5)
        place = (x, at(4) + 0.28, name, KINETIC, "center") if name == "c" else (x + 0.12, (at(a) + at(b)) / 2, name, KINETIC, "right")
        text(c, *place, gap=0, size="normalsize")
