"""F7, Chapter 12, fig:brk-error-far. Three curves with a slope at the start and with valleys at different places."""

from _f7_12 import MIRROR, TURN, VIOLET, line, marble, page, plot, tie

from chb.figlib import FULL, figure

CASES = ((1, 4, MIRROR, "dashed"), (2, 4, TURN, "solid"), (2, 2, VIOLET, "dash dot"))


@figure("f7-12-error-theorem-says-how-far", size=(FULL, 3.2), kind="graph",
        alt="The energy over the shift q, from 0 to 1.6, for three pairs of numbers. For A = 1 and k = 4 the valley lies at 0.25 and is 0.125 deep. For A = 2 and k = 4 it lies at 0.5 and is 0.5 deep. For A = 2 and k = 2 it lies at 1 and is 1 deep. All three curves go down from the start.")
def far(c):
    page(c, FULL, 3.2)
    p = plot(c, (1.0, 0.6), (9.6, 7.4), (0, 1.75), (-1.15, 0.62), "q", "E")
    for k, (a, spring, color, dash) in enumerate(CASES):
        end = min(1.7, 2 * a / spring + (0.24 if spring == 4 else 0))
        line(c, p, lambda q, a=a, s=spring: -a * q + s * q * q / 2, 0, end, color=color, width=2.4, dash=dash)
        q0, gain = a / spring, a * a / (2 * spring)
        tie(c, p(q0, 0), p(q0, -gain), color=color)
        marble(c, p(q0, -gain), color=color)
        c.label((p(q0, 0)[0], p(0, 0.1)[1]), f"{q0:g}", pos="center", size="small", color=color)
        y = 6.6 - 0.75 * k
        c.segment((10.1, y), (10.9, y), color=color, width=2.4, dash=dash)
        c.label((11.05, y), f"A = {a},\\; k = {spring}", pos="right", gap=0, size="small")
