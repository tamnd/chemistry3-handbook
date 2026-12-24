"""F5, Chapter 10: ten levels, the shares of the program and the law of Boltzmann."""

import math

from _f5_10 import CHOSEN, LOST, Dice, Frame, ladder, page, says

from chb.figlib import FULL, figure


@figure("f5-10-ladder-of-levels", size=(FULL, 2.6), kind="graph",
        alt="Bars for the share on the levels 0 to 9. They fall from 39 percent on level 0 over 24, 15 and 9 percent to less than one percent on "
            "level 8. A ring sits on the top of each bar, and it shows the law of Boltzmann.")
def tenfold(c):
    page(c, FULL, 2.6)
    f = Frame(c, (1.15, 1.05, 13.2, 5.9), (-0.6, 9.6), (0, 44), range(10), (0, 10, 20, 30, 40), xlabel="level", ylabel="percent of the moves")
    seen = ladder(10, 0.5, 200_000, Dice(10))
    total = sum(math.exp(-0.5 * i) for i in range(10))
    law = [math.exp(-0.5 * i) / total for i in range(10)]
    assert max(abs(a - b) for a, b in zip(seen, law, strict=True)) < 0.012
    for i, (a, b) in enumerate(zip(seen, law, strict=True)):
        f.bar(i, 100 * a, 0.7, color=CHOSEN, width=0.9, fill="#DBEAFE")
        c.circle(f(i, 100 * b), 0.14, n=30, color=LOST, width=1.7)
    says(c, 6.2, 4.9, "bars: 200,000 moves of the program", color=CHOSEN)
    says(c, 6.2, 4.4, "rings: the law of Boltzmann", color=LOST)
    says(c, 6.2, 3.7, "Each ring stands at 0.61 of the one before.")
