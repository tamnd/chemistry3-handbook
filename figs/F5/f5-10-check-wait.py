"""F5, Chapter 10, for a question: the mean wait against the number of copies left."""

from _f5_10 import CHOSEN, LN2, Frame, page

from chb.figlib import WIDE, figure


@figure("f5-10-check-wait", size=(WIDE, 2.4), kind="graph",
        alt="A falling curve of the mean wait against the number of copies left, on a grid. It passes 14.4 minutes at 1, 4.8 at 3, 2.9 at 5 and 1.4 at 10. "
            "No point is marked.")
def wait(c):
    page(c, WIDE, 2.4)
    f = Frame(c, (0.8, 1.05, 10.6, 5.4), (0, 12), (0, 15), range(0, 13), range(0, 16, 3), xlabel="copies left", ylabel="mean wait in minutes", grid=True)
    unit = 10 / LN2
    assert round(unit / 5, 1) == 2.9
    f.function(lambda n: unit / n, 1, 12, color=CHOSEN, width=1.8)
    for n in range(1, 13):
        c.circle(f(n, unit / n), 0.075, n=16, color=CHOSEN, width=0.6, fill=CHOSEN)
