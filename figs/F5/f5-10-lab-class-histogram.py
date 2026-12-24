"""F5, Chapter 10, the lab: the throw at which the last of thirty cards goes, in forty games of the program."""

from _f5_10 import CHOSEN, LOST, Dice, Frame, page, says, steps

from chb.figlib import FULL, figure


@figure("f5-10-lab-class-histogram", size=(FULL, 2.6), kind="graph",
        alt="Bars for forty games by the throw of the last card: 2 games at throw 3, 5 at 4, 1 at 5, 11 at 6, 11 at 7, 3 at 8, 5 at 9 and 2 at 10. A line with rings "
            "for the exact chance rises from 1 game at throw 3 to 9 at throw 5 and 6 and falls to less than one game at throw 11.")
def games(c):
    page(c, FULL, 2.6)
    dice, seen = Dice(10), [0] * 40
    for _ in range(40):
        seen[steps(30, 39, 0.5, dice).index(0)] += 1
    assert seen[2:12] == [0, 2, 5, 1, 11, 11, 3, 5, 2, 0]
    f = Frame(c, (1.05, 1.05, 13.2, 5.9), (1.4, 13.6), (0, 13), range(2, 14), (0, 5, 10), xlabel="throw at which the last card goes", ylabel="games")
    for t in range(2, 14):
        if seen[t]:
            f.bar(t, seen[t], 0.72, color=CHOSEN, width=0.9, fill="#DBEAFE")
    line = [(t, 40 * ((1 - 2.0**-t)**30 - (1 - 2.0**(1 - t))**30)) for t in range(2, 14)]
    f.line(line, color=LOST, width=1.3)
    for p in line:
        c.circle(f(*p), 0.09, n=20, color=LOST, width=1.2, fill="white")
    says(c, 8.3, 5.5, "bars: forty games of the program", color=CHOSEN)
    says(c, 8.3, 5.0, "line: the exact chance", color=LOST)
