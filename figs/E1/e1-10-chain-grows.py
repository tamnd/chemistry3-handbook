"""E1, Chapter 10, fig:glu-chain-grows. The chain of instant glue after the start, one step, two steps and nine steps."""

from _e1_10 import CHAIN, WATER, minus, page, tint, unit_ball, words

from chb.figlib import FULL, figure

ROWS = ((0, "the start"), (1, "after 1 step"), (2, "after 2 steps"), (9, "after 9 steps"))


@figure("e1-10-chain-grows", size=(FULL, 2.2), kind="particles",
        alt="Four rows of balls in a line, each with a small blue drop, the water, at its left end. At the start one unit follows the drop, after one step two, after two steps three, after nine "
            "steps ten. In each row the last unit is dark and has a minus sign, and a loose unit waits right of it.")
def grows(c):
    page(c, FULL, 2.2)
    for k, (steps, name) in enumerate(ROWS):
        y = 4.9 - 1.25 * k
        words(c, 0.15, y, name, pos="right", gap=0)
        x = 3.3
        c.circle((x, y), 0.17, color=WATER, width=1.0, fill=tint(WATER, 0.6))
        for j in range(steps + 1):
            q = (x + 0.68 * (j + 1), y)
            c.segment((q[0] - (0.42 if j else 0.45), y), (q[0] - 0.22, y), color="ink", width=1.6)
            unit_ball(c, q, 0.23, dark=j == steps)
        minus(c, (q[0] + 0.16, y + 0.2), 0.14)
        w = (q[0] + 1.35, y)
        unit_ball(c, w, 0.23)
        c.arrow((w[0] - 0.33, y), (q[0] + 0.38, y), color="muted", width=0.9)
    words(c, 9.4, 4.9, ["blue drop: water", "dark: the end that grows"], pos="right", size="footnotesize")
