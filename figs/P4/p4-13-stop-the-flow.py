"""P4, Chapter 13, fig:jum-stop-the-flow. What is left at the first look, for three dead times."""

from _p4_13 import BACK, FORWARD, FULL, HIDDEN, frame, math, page

from chb.figlib import figure

LG = math.log10


@figure("p4-13-stop-the-flow", size=(FULL, 2.85), kind="graph",
        alt="The part that is left at the first look against the rate constant in powers of ten, for dead times of 5, 1 and 0.2 milliseconds. Each curve falls from 100 percent "
            "to zero, and a shorter dead time moves the fall to larger constants. A dashed line marks 5 percent.")
def stop(c):
    page(c, FULL, 2.85)
    f = frame(c, (0, 5), (0, 100), (1.3, 1.05, 12.0, 6.2))
    f.axes("k", "\\mathrm{left\\ at\\ the\\ first\\ look}", "1/s", "\\%", xticks=range(6), xticklabels=["1", "10", "100", "1{,}000", "10{,}000", "100{,}000"],
           yticks=(0, 25, 50, 75, 100), over=0.3)
    f.curve(lambda e: 5, 0, 5, color="muted", width=1.0, dash="dashed")
    for dead, colour, words, y in ((5e-3, BACK, "5 ms", 62), (1e-3, HIDDEN, "1 ms", 62), (0.2e-3, FORWARD, "0.2 ms", 62)):
        f.curve(lambda e, d=dead: 100 * math.exp(-(10 ** e) * d), 0, 5, color=colour, width=2.0, n=400)
        c.text(f(LG(-math.log(y / 100) / dead), y), words, pos="right", gap=6, color=colour)
    c.text(f(0.1, 11), "a signal of 5 percent", pos="right", gap=0, color="muted")
