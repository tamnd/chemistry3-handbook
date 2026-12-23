"""Q1, Chapter 13, fig:scf-size-of-the-job. The number of different pushes against the number of functions."""
from _q1_13 import FULL, KINETIC, SQUARE, TOTAL, frame, math, page

from chb.figlib import figure


def pushes(n):
    pairs = n * (n + 1) // 2
    return pairs * (pairs + 1) // 2


@figure("q1-13-problem-size-of-the-job", size=(FULL, 3.0), kind="graph",
        alt="A straight rising line on two logarithmic scales. The points: 2 functions, 6 pushes; water with 7, 24, 58, 115 and 201 functions, from 406 to 206 million pushes; and 1000 functions with 125 thousand million. "
            "A dashed line of slope 4, N to the fourth over 8, lies on the points except at the lower end.")
def job(c):
    page(c, FULL, 3.0)
    assert [pushes(n) for n in (2, 7, 24, 58, 115, 201)] == [6, 406, 45150, 1464616, 22247785, 206075451] and round(pushes(1000) / 1e11, 2) == 1.25
    f = frame(c, (0, 3.3), (0, 12), (1.6, 1.35, 11.4, 6.8))
    f.axes("", "", xticks=(0, 1, 2, 3), xticklabels=("1", "10", "100", "1000"), yticks=(0, 3, 6, 9, 12), yticklabels=("1", "$10^3$", "$10^6$", "$10^9$", "$10^{12}$"), over=0.2)
    c.label((6.5, 0.45), r"\text{number of functions } N", pos="center")
    c.text((0.1, 7.25), "different pushes", pos="right", gap=0, color="muted")
    c.path([f(0.23, 4 * 0.23 - math.log10(8)), f(3.2, 4 * 3.2 - math.log10(8))], color="muted", width=1.1, dash="dashed")
    c.label(f(1.1, 4 * 1.1 - math.log10(8)), "N^4/8", pos="above left", color="muted", gap=4)
    for n, words in ((2, "$\\mathrm{H}_2$, smallest set"), (7, "water, smallest set"), (24, ""), (58, "water, the set of the text"), (115, ""), (201, "water, 201 functions"), (1000, "a large molecule")):
        p = (math.log10(n), math.log10(pushes(n)))
        f.point(*p, color=KINETIC if n == 1000 else TOTAL if n == 2 else SQUARE, r=2.8)
        if n == 2:
            c.text(f(0.62, 0.45), words, pos="right", gap=0)
        elif words and n != 1000:
            c.text(f(*p), words, pos="right", gap=8, color=SQUARE)
        elif words:
            c.text(f(*p), words, pos="left", gap=8, color=KINETIC)
