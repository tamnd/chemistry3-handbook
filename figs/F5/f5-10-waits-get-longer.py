"""F5, Chapter 10: the mean wait for the next event against the number of copies that are left."""

from _f5_10 import CHOSEN, LN2, Frame, page, says

from chb.figlib import FULL, figure


@figure("f5-10-waits-get-longer", size=(FULL, 2.5), kind="graph",
        alt="Dots for 1 to 30 copies left. The mean wait is 14.4 minutes with one copy, 7.2 with two, 4.8 with three, and falls below one minute from "
            "15 copies on. With 30 copies it is 0.48 minutes.")
def waits(c):
    page(c, FULL, 2.5)
    f = Frame(c, (1.0, 1.05, 13.2, 5.65), (0, 31), (0, 15.5), (1, 5, 10, 15, 20, 25, 30), (0, 5, 10, 15), xlabel="copies left", ylabel="mean wait in minutes")
    unit = 10 / LN2
    late, early = sum(unit / n for n in (1, 2)), sum(unit / n for n in range(7, 31))
    assert abs(late - early) < 1.0 and unit / 15 < 1 < unit / 14
    for n in range(1, 31):
        c.segment(f(n, 0), f(n, unit / n), color="#A9BCE8", width=1.4)
        c.circle(f(n, unit / n), 0.085, n=20, color=CHOSEN, width=0.7, fill=CHOSEN)
    for n, words in ((1, "14.4 min: the last copy"), (2, "7.2 min"), (3, "4.8 min")):
        x, y = f(n, unit / n)
        says(c, x + 0.22, y + 0.12, words)
    x, y = f(30, unit / 30)
    says(c, x - 0.75, y + 0.45, "0.48 min")
