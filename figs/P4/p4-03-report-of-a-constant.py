"""P4, Chapter 3, fig:hon-report-of-a-constant. Two reports of the same constant."""

from _p4_03 import BACK, FORWARD, FULL, card, lines, page, tint

from chb.figlib import figure

SIX = (("number", "k = 0.090 ± 0.003 per minute"), ("what", "N₂O₅ in the gas, 55 °C, order one"), ("data", "2 runs; run 26: 16 readings, 22 to 97 percent"),
       ("fit", "mean of the steps, with the end of the paper"), ("the ±", "scatter between runs, 13 runs"), ("readings", "J. Am. Chem. Soc. 1921, page 63"))


@figure("p4-03-report-of-a-constant", size=(FULL, 2.3), kind="story",
        alt="Two cards. Left, in red: k = 0.09137 per minute, r squared = 0.99997, and nothing else. Right, in green, six lines: the number with its "
            "uncertainty, what was measured, the data, the fit, what the uncertainty contains, and where the readings are.")
def reports(c):
    page(c, FULL, 2.3)
    card(c, 0.05, 1.5, 4.0, 4.3, color=BACK, fill=tint(BACK, 0.93), width=1.0)
    c.label((2.02, 3.35), "k = 0.09137\\ \\mathrm{min}^{-1}", pos="center")
    c.label((2.02, 2.45), "r^2 = 0.99997", pos="center")
    card(c, 4.35, 0.1, 13.4, 5.7, color=FORWARD, fill=tint(FORWARD, 0.93), width=1.0)
    for i, (name, words) in enumerate(SIX):
        y = 5.2 - 0.9 * i
        lines(c, 4.55, y, f"{i + 1}  {name}", color=FORWARD)
        lines(c, 6.5, y, words)
