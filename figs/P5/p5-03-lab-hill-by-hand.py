"""P5, Chapter 3, fig:rgd-lab-hill. The hill of the paper lab: bars for 100 K and rings for 200 K."""

from _p5_03 import FULL, SHAKE, TURN, Frame, figure, math, page, say, says, tint

H = 2.6


def percent(s, top=60):
    n = [(2 * j + 1) * math.exp(-s * j * (j + 1)) for j in range(top)]
    return [100 * v / sum(n) for v in n]


@figure("p5-03-lab-hill-by-hand", size=(FULL, H), kind="graph",
        alt="Bars for J = 0 to 13 at 100 K. They rise from 2.7 to 14.2 percent at J = 4 and fall to 0.5 percent. Rings for 200 K make a flatter hill with its top of 10 percent at J = 5 and 6, and at J = 13 a ring stands at 3 percent, high above the bar.")
def draw(c):
    page(c, FULL, H)
    cold, warm = percent(0.02766), percent(0.01383)
    assert round(cold[4], 1) == 14.2 and round(warm[5], 1) == round(warm[6], 1) == 10.0 and round(warm[13], 1) == 3.0
    f = Frame(c, (-0.6, 13.8), (0, 15), (1.0, 1.25, 12.8, 5.6))
    f.axes("", "", xticks=range(14), yticks=(0, 5, 10, 15), over=(0.25, 0.25))
    for j in range(14):
        a, b = f(j - 0.32, 0), f(j + 0.32, cold[j])
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(TURN, 0.55), color=TURN)
    for j in range(14):
        c.circle(f(j, warm[j]), 0.12, color=SHAKE, width=1.5, fill="white")
    say(c, *(f(5.6, 13.6)), "bars: 100 K", color=TURN, size="normalsize")
    say(c, *(f(8.6, 9.2)), "rings: 200 K", color=SHAKE, size="normalsize")
    say(c, 0.1, 6.25, "percent of the molecules", color="mutedtext")
    say(c, 13.0, 0.5, "$J$", pos="left")
    says(c, 1.0, 0.4, "calculated for carbon monoxide", pos="right")
