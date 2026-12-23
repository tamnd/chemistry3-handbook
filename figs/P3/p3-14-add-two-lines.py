"""P3, Chapter 14, fig:cou-add-two-lines. Tin ore, carbon, and their sum against the temperature."""

from _p3_14 import FULL, PAY, SUM, UP, crossing, figure, gibbs, page, pl, words

H = 3.4


def total(t):
    return gibbs("CO", t) - gibbs("SnO2", t)


ZERO = crossing(total, lambda t: 0.0, 700, 1100)
assert abs(ZERO - 916) < 1


@figure("p3-14-add-two-lines", size=(FULL, H), kind="graph",
        alt="A graph of the standard Gibbs energy against the temperature from 298 to 1400 K. The brown line of splitting tin ore falls from plus 516 to plus 285. The blue line of burning carbon to carbon monoxide "
            "falls from minus 274 to minus 469. The green line of the sum falls from plus 242 to minus 184 and crosses zero at 916 K.")
def two_lines(c):
    page(c, FULL, H)
    f = pl.Frame(c, (200, 1400), (-600, 600), box=(1.6, 0.9, 9.6, 7.6))
    f.axes("T", r"\Delta G^\circ", "K", "kJ/mol", xticks=range(200, 1401, 200), yticks=range(-600, 601, 200), over=0.25)
    c.segment(f(200, 0), f(1400, 0), width=0.9)
    f.curve(lambda t: -gibbs("SnO2", t), 298.15, 1400, color=UP)
    f.curve(lambda t: gibbs("CO", t), 298.15, 1400, color=PAY)
    f.curve(total, 298.15, 1400, color=SUM, width=2.2)
    c.points([f(ZERO, 0)], r=3, color=SUM)
    c.text(f(ZERO + 25, 60), f"{ZERO:.0f} K", pos="right", color=SUM)
    words(c, f(1420, 285), ["the ore splits", r"$\ce{SnO2 -> Sn + O2}$"], pos="right", colour=UP)
    words(c, f(1420, -469), ["carbon burns", r"$\ce{2C + O2 -> 2CO}$"], pos="right", colour=PAY)
    words(c, f(1420, -170), "the sum", pos="right", colour=SUM)
    words(c, f(480, -60), "stays a stone", colour="mutedtext", size="footnotesize")
    words(c, f(1230, 60), "gives tin", colour="mutedtext", size="footnotesize")
