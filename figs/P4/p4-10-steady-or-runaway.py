"""P4, Chapter 10, fig:whl-runaway. The number of carriers for five differences of branches and ends."""

from _p4_10 import BACK, FORWARD, FULL, frame, math, np, page

from chb.figlib import figure


def many(phi, t):
    return t if phi == 0 else math.expm1(phi * t) / phi


assert [round(many(p, 50), 1) for p in (-1, -0.1, 0)] == [1.0, 9.9, 50] and round(many(0.1, 50)) == 1474 and round(many(1, 10)) == 22025
FIVE = ((-1, FORWARD, 50), (-0.1, FORWARD, 50), (0, "ink", 50), (0.1, BACK, 50), (1, BACK, 11.6))


@figure("p4-10-steady-or-runaway", size=(FULL, 3.0), kind="graph",
        alt="The number of carriers on an axis of factors of ten, from one tenth to 100,000, against the time from 0 to 50. For the difference "
            "minus 1 the line lies flat at 1, for minus 0.1 it bends to 10, for 0 it reaches 50, for 0.1 it goes up straight to about 1500, and "
            "for 1 it leaves the top at the time 11.5.")
def runaway(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 50), (-1, 5), (1.3, 0.95, 10.6, 6.6))
    f.axes("t", "n", "", "", xticks=range(0, 51, 10), yticks=range(-1, 6),
           yticklabels=("0.1", "1", "10", "100", "1000", "10^4", "10^5"), over=0.25)
    for phi, colour, end in FIVE:
        ts = np.concatenate([np.linspace(0.1, 2, 40), np.linspace(2, end, 200)[1:]])
        ys = [math.log10(many(phi, t)) for t in ts]
        keep = [(t, y) for t, y in zip(ts, ys, strict=True) if y <= 5]
        f.curve(([t for t, _ in keep], [y for _, y in keep]), color=colour)
        name = f"\\varphi = {phi:g}"
        if phi == 1:
            c.label(f(12.4, 4.5), name, pos="right", gap=2, color=colour)
        else:
            c.label(f(50, ys[-1]), name, pos="right", gap=5, color=colour)
