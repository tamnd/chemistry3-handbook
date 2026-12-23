"""P4, Chapter 12, fig:cro-law-ends. Three forms of the salt law for a product of +2, up to 0.1 mol/L."""

from _p4_12 import BACK, FORWARD, FULL, HIDDEN, frame, math, page, salted

from chb.figlib import figure


def plain(i):
    return 10 ** (1.02 * 2 * math.sqrt(i))


def davies(i):
    return 10 ** (1.02 * 2 * (math.sqrt(i) / (1 + math.sqrt(i)) - 0.3 * i))


@figure("p4-12-where-the-law-ends", size=(FULL, 2.7), kind="graph",
        alt="Three curves from one point at 1. Up to about 0.005 moles per litre they cannot be told apart. At 0.1 the plain root has reached 4.4, the form with "
            "the divisor 3.1, and the rule of Davies 2.7.")
def ends(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 0.1), (1, 5), (1.5, 1.1, 10.4, 6.1))
    f.axes("I", "k/k_0", "mol/L", "", xticks=(0, 0.02, 0.04, 0.06, 0.08, 0.1), yticks=(1, 2, 3, 4, 5))
    rows = ((plain, HIDDEN, "dotted", "the plain root", (1.60, 4.42)), (lambda i: salted(2, i), FORWARD, "solid", "with the divisor", (1.53, 3.09)),
            (davies, BACK, "dashed", "Davies", (1.51, 2.68)))
    for fn, colour, dash, words, check in rows:
        assert all(abs(fn(i) - v) < 0.006 for i, v in zip((0.01, 0.1), check, strict=True)), (words, fn(0.01), fn(0.1))
        xs = [0.1 * (k / 150) ** 2 for k in range(151)]
        f.curve((xs, [fn(x) for x in xs]), color=colour, width=2.0, dash=dash)
        c.text(tuple(f(0.1, fn(0.1)) + (0.2, 0)), words, pos="right", gap=0, color=colour)
