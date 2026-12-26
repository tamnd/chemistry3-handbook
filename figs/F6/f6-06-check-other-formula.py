"""F6, Chapter 6, fig:atw-check-formula. Two particles for ammonia in the signs of 1808: azote has a line, hydrogen has a point."""

from _f6_06 import GREY, INK, figure, math, page, say


def azote(c, x, y, r=0.42):
    c.circle((x, y), r, n=48, color=INK, fill="white", width=1.4)
    c.segment((x, y - r), (x, y + r), color=INK, width=1.4)


def hydrogen(c, x, y, r=0.42):
    c.circle((x, y), r, n=48, color=INK, fill="white", width=1.4)
    c.circle((x, y), 0.06, n=16, color=INK, fill=INK)


@figure("f6-06-check-other-formula", size=(4.5, 1.65), aspect="auto", kind="drawing",
        alt="Two particles. A is a circle with a line and a circle with a point, side by side. B is one circle with a line and "
            "three circles with a point around it.")
def check_other_formula(c):
    page(c, 4.5, 1.65)
    azote(c, 2.4, 2.4)
    hydrogen(c, 3.24, 2.4)
    say(c, 2.82, 0.55, r"\textbf{A}", size="normalsize")
    x, y = 8.2, 2.35
    azote(c, x, y)
    for a in (90, 210, 330):
        hydrogen(c, x + 0.84 * math.cos(math.radians(a)), y + 0.84 * math.sin(math.radians(a)))
    say(c, x, 0.55, r"\textbf{B}", size="normalsize")
    c.segment((5.6, 0.3), (5.6, 3.9), color=GREY, width=0.6)
