"""F5, Chapter 10: the chance of each count after one half-life, exact and from a thousand cells."""

from _f5_10 import CHOSEN, LOST, Dice, Frame, chances, page, says, steps

from chb.figlib import FULL, figure


@figure("f5-10-how-often-fifteen", size=(FULL, 2.7), kind="graph",
        alt="Bars for the chance of 5 to 25 copies left. The highest bar is at 15 with 14.4 percent, and the bars fall evenly on both sides, to about 5 "
            "percent at 11 and 19 and to almost nothing at 7 and 23. Dots from a thousand cells lie on or close to the tops of the bars.")
def often(c):
    page(c, FULL, 2.7)
    f = Frame(c, (1.15, 1.05, 13.2, 6.15), (4.4, 25.6), (0, 16), range(5, 26), (0, 5, 10, 15), xlabel="copies left after one half-life",
              ylabel="percent of the cells")
    exact, dice, seen = chances(), Dice(10), [0] * 31
    for _ in range(1000):
        seen[steps(30, 1, 0.5, dice)[1]] += 1
    assert seen[13:18] == [97, 136, 146, 143, 107] and round(100 * exact[15], 1) == 14.4
    for j in range(5, 26):
        f.bar(j, 100 * exact[j], 0.8, color="muted", width=0.6, fill="#C7D2FE" if j == 15 else "#E5E7EB")
    for j in range(5, 26):
        c.circle(f(j, seen[j] / 10), 0.095, n=20, color=LOST, width=0.7, fill=LOST)
    says(c, 1.6, 5.6, "bars: exact", color="ink")
    says(c, 1.6, 5.1, "dots: 1000 cells", color=LOST)
    x, y = f(15, 15.4)
    c.text((x, y), "14.4", color=CHOSEN)
