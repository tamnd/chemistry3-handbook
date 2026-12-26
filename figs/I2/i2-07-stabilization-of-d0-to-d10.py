"""I2, Chapter 7, fig:hmp-stabilization. The stabilization of high-spin ions with six neighbours in gaps, from no d electron to ten."""

from _i2_07 import BETWEEN, bar, fill, frame, gains, page, say
from chb.figlib import FULL, figure


@figure("i2-07-stabilization-of-d0-to-d10", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars for 0 to 10 d electrons with six neighbours and high spin: 0, 0.4, 0.8, 1.2, 0.6, 0, 0.4, 0.8, 1.2, 0.6, 0 gaps. The two halves are the same, and the tops stand at 3 and 8.")
def stabilization(c):
    page(c, FULL, 2.6)
    g = frame(c, (-0.5, 10.5), (0, 1.45), (1.3, 1.45, 13.2, 5.8))
    g.axes("", "", xticks=(), yticks=(0, 0.4, 0.8, 1.2), over=0.0, grid=False)
    for n in range(11):
        x, y = g(n, gains(n))
        if gains(n):
            bar(c, x - 0.3, x + 0.3, 1.45, y, BETWEEN, 0.5)
        say(c, x, y + 0.28, f"{gains(n):.1f}" if gains(n) else "0", bold=True)
        say(c, x, 1.07, str(n))
        low, high = (sum(map(len, shelf)) for shelf in fill(n))
        say(c, x, 0.5, f"{low}, {high}", small=True, hue="muted")
    say(c, 0.1, 6.2, "stabilization, in gaps", pos="right", hue="muted")
    say(c, 1.0, 1.07, "d", pos="left", hue="muted")
    say(c, 1.1, 0.5, "low, high", pos="left", small=True, hue="muted")
