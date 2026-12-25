"""P5, Chapter 3, fig:rgd-one-becomes-two. The two parts of the first line of OCS against the square of the field."""

from _p5_03 import FULL, OCS, COMMON, SHAKE, TURN, Frame, figure, page, say, says

H = 2.55
B = OCS[COMMON]
X = 0.7152 * 503.4117                                               # MHz for 1000 V/cm
UP, LOW = 4 / 15 * X * X / B, 7 / 60 * X * X / B                      # MHz for one (kV/cm) squared


@figure("p5-03-one-line-becomes-two", size=(FULL, H), kind="graph",
        alt="The shift of the line in megahertz against the square of the field, from 0 to 1. Two straight lines begin at zero. The upper one reaches 5.7 megahertz, the lower one 2.5 megahertz.")
def draw(c):
    page(c, FULL, H)
    assert abs(UP - 5.68) < 0.01 and abs(LOW - 2.49) < 0.01
    f = Frame(c, (0, 1), (0, 6), (1.0, 1.3, 9.3, 5.4))
    f.axes("", "", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 2, 4, 6), over=(0.25, 0.25))
    f.curve(([0, 1], [0, UP]), color=TURN, width=1.8)
    f.curve(([0, 1], [0, LOW]), color=SHAKE, width=1.8, dash="dashed")
    say(c, *(f(1, UP) + (0.2, 0)), "$M = 0$", color=TURN, size="normalsize")
    say(c, *(f(1, LOW) + (0.2, 0)), r"$M = +1$ and $-1$", color=SHAKE, size="normalsize")
    c.arrow(f(0.86, 0.86 * LOW), f(0.86, 0.86 * UP), width=0.9, both=True)
    say(c, *(f(0.86, 0.86 * (UP + LOW) / 2) + (0.12, 0)), "the splitting")
    say(c, 0.1, 6.1, "shift from 12,163 MHz, in MHz", color="mutedtext")
    say(c, 9.6, 0.6, "square of the field, (kV/cm)²", pos="left", color="mutedtext")
    says(c, 13.2, 0.6, "calculated")
