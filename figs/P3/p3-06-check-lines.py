"""P3, Chapter 6, fig:gib-check-lines. Three falling lines of one substance, for a check question."""

from _p3_06 import STOCK, page, ph, say

from chb.figlib import WIDE, figure

H = 2.8
one = lambda t: -0.020 * (t - 180)
two = lambda t: -0.045 * (t - 180)
three = lambda t: two(240) - 0.110 * (t - 240)
assert one(180) == two(180) == 0 and two(240) == three(240) and three(180) > 0


@figure("p3-06-check-lines", size=(WIDE, H), kind="graph",
        alt="Three straight lines of the Gibbs energy against the temperature from 100 to 320 kelvin, with the numbers 1, 2 and 3. Line 1 is the flattest, line 3 the steepest. Lines 1 and 2 cross at 180 kelvin, "
            "lines 2 and 3 at 240 kelvin.")
def which(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (100, 320), (-9, 9), box=(0.7, 0.75, 9.0, 6.3))
    f.axes("T", "G", "K", "kJ", xticks=(100, 140, 180, 220, 260, 300), yticks=(-8, -4, 0, 4, 8), over=0.25, grid=True)
    for g, t0, col, n, t1 in ((one, 100, STOCK, "1", 320), (two, 100, "#7C3AED", "2", 320), (three, 136, "#B45309", "3", 284)):
        f.curve(g, t0, t1, color=col)
        say(c, *f(t1, g(t1)), n, col, "right", gap=4, size="large")
