"""P4, Chapter 3, fig:hon-weight-by-hand. The still picture of interactive/weight-by-hand: the earned weight, power 2."""

from _p4_03 import C26, FORWARD, FULL, HIDDEN, T26, USED, frame, line, math, np, page

from chb.figlib import figure


def k_of(power):
    return -line(T26, np.log(C26), (C26 / C26[0]) ** power).b


P = 2.0
assert [f"{k_of(p):.4f}" for p in (0, 1, 2)] == ["0.0900", "0.0908", "0.0914"]
L = line(T26, np.log(C26), C26 ** P)


@figure("p4-03-weight-by-hand", size=(FULL, 2.4), kind="graph",
        alt="Left, ln c against the time with dots whose area is the weight, the square of c; the late dots are tiny, and a line goes through the "
            "early ones. Right, the constant against the power of c in the weight: 0.0900 at power 0, up to 0.0914 at power 2 and then nearly flat, with a marker "
            "at 2.")
def weigh(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 40), (2, 6), (0.95, 0.95, 6.3, 5.3))
    f.axes("t", "\\ln c", "min", "", xticks=(0, 10, 20, 30, 40), yticks=(2, 3, 4, 5, 6), over=0.2)
    c.segment(f(0, L.a), f(39.5, L.a + 39.5 * L.b), color=HIDDEN, width=1.1)
    for t, y in zip(T26, C26, strict=True):
        c.point(f(t, math.log(y)), color=USED, r=max(0.7, 4.2 * (y / C26[0]) ** (P / 2)))
    g = frame(c, (0, 4), (0.0895, 0.0925), (8.6, 0.95, 12.3, 5.3))
    g.axes("p", "k", "", "1/min", xticks=(0, 1, 2, 3, 4), yticks=(0.090, 0.091, 0.092), yticklabels=("0.090", "0.091", "0.092"), over=0.2)
    g.curve(k_of, 0, 4, color=FORWARD, n=60)
    c.helper(g(P, 0.0895), g(P, k_of(P)))
    g.point(P, k_of(P), color=FORWARD, r=3)
