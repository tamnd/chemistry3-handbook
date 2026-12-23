"""P4, Chapter 13, fig:jum-same-end-for-each-order. Three laws, one kind of end."""

from _p4_13 import BACK, FORWARD, FULL, USED, frame, math, np, page

from chb.figlib import figure

LN10 = math.log(10)
# A <=> B; A + B <=> C with [A] = [B]; 2 A <=> A2: the distance x with the same tau near rest, x = 1 is the amount at rest
CURV = (0.0, 0.45, 1.6)                                # dx/dt = -x - q x^2


def x_of(t, q, x0=6.0):
    e = math.exp(-t)
    return x0 * e / (1 + q * x0 * (1 - e))


ENDS = [math.log(x_of(4, q) / x_of(5, q)) for q in CURV]
assert np.allclose(ENDS, 1, atol=0.02)


@figure("p4-13-same-end-for-each-order", size=(FULL, 2.9), kind="graph",
        alt="The distance from rest against time on a logarithmic axis for three reactions. One line is straight from the start. Two others fall steeply at first. After "
            "about two units of time all three are straight and parallel.")
def ends(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 5), (-3, 1), (1.4, 1.05, 11.4, 6.2))
    f.axes("t/\\tau", "\\mathrm{distance\\ from\\ rest}", "", "", xticks=range(6), yticks=(-3, -2, -1, 0, 1), yticklabels=["0.001", "0.01", "0.1", "1", "10"], over=0.3)
    for q, colour in ((CURV[0], FORWARD), (CURV[1], USED), (CURV[2], BACK)):
        f.curve(lambda u, q=q: math.log10(x_of(u, q)), 0, 5, color=colour, width=2.0, n=300)
    for q, tex, colour in ((CURV[0], "\\mathrm{A \\rightleftharpoons B}", FORWARD), (CURV[1], "\\mathrm{A + B \\rightleftharpoons C}", USED),
                           (CURV[2], "\\mathrm{2A \\rightleftharpoons A_2}", BACK)):
        c.label(f(5, math.log10(x_of(5, q))), tex, pos="right", gap=5, color=colour)
    c.text(f(4.2, 0.55), "near rest: parallel", pos="center", color="muted")
