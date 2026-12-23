"""P4, Chapter 4, fig:ste-how-often. The list for N2O5: how often each step runs for one turn of the equation."""

from _p4_04 import FORMED, FORWARD, FULL, HIDDEN, ce, page, step, table

from chb.figlib import figure

STEPS = ("N2O5 -> NO2 + NO3", "NO2 + NO3 -> NO + O2 + NO2", "NO + NO3 -> 2NO2")
TIMES = (2, 1, 1)
NO3, NO = (1, -1, -1), (0, 1, -1)
assert sum(a * b for a, b in zip(TIMES, NO3, strict=True)) == 0 and sum(a * b for a, b in zip(TIMES, NO, strict=True)) == 0


@figure("p4-04-how-often-each-step", size=(FULL, 2.35), kind="mechanism",
        alt="Three steps in frames with the numbers 2, 1 and 1 at the side. A small table has the two hidden substances. The row of NO3 has 2 times plus 1 and "
            "two times minus 1, the row of NO has 0, plus 1 and minus 1. Both add up to zero. The sum is 2 N2O5 gives 4 NO2 and O2.")
def often(c):
    page(c, FULL, 2.35)
    for i, (line, n) in enumerate(zip(STEPS, TIMES, strict=True)):
        y = 4.75 - 1.05 * i
        step(c, 1.1, y, 6.3, 0.8, i + 1, line)
        c.label((0.55, y + 0.4), rf"{n}\times", pos="center", color=FORMED)
    c.segment((0.2, 2.3), (7.4, 2.3), width=0.9)
    c.label((4.4, 1.75), ce("2N2O5 -> 4NO2 + O2"), pos="center")
    at = table(c, 8.3, 5.15, ("2\\times", "1\\times", "1\\times"),
               ((r"\mathrm{NO_3}", [a * b for a, b in zip(TIMES, NO3, strict=True)]), (r"\mathrm{NO}", NO)),
               first=1.2, cw=0.95, rh=0.75, top="", colors={0: HIDDEN, 1: HIDDEN})
    for i in (0, 1):
        x, y = at(i, 2)
        c.label((x + 0.62, y), "= 0", pos="right", gap=0, color=FORWARD)
    c.text((8.3, 2.3), "hidden: made as often", pos="right", gap=0, color=HIDDEN)
    c.text((8.3, 1.85), "as it is used", pos="right", gap=0, color=HIDDEN)
    c.text((0.2, 0.7), "One turn of the equation. This says nothing about the speed.", pos="right", gap=0, color="muted")
