"""M1, Chapter 14: mass curves of the samples P, Q and R beside the sample before the cuts."""

import math

from _m1_14 import GREY, ONE, graph, hill, page, says, tint, words

from chb.figlib import FULL, figure

def number(y):
    return math.exp(-y)


def cut(y):
    return 1 / (1 + math.exp(-4 * (y - 3.5)))


CURVES = {"P": lambda y: y * y * (number(y) * (1 - cut(y)) + 4 * number(2 * y) * cut(2 * y)), "Q": lambda y: hill(y, 2), "R": lambda y: y * y * math.exp(-(y + 0.12))}

H = 2.5


@figure("m1-14-check-after-the-cut", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three panels with a logarithmic axis of the molar mass, each with the same grey hill. P: the right slope of the hill is gone "
             "and the middle is higher, the left side is as before. Q: the hill has the same shape and lies farther left. R: the hill is a "
             "bit lower and stands at the same place.")
def three_samples(c):
    page(c, FULL, H)
    for k, (name, curve) in enumerate(CURVES.items()):
        x = 0.45 + 4.45 * k
        f = graph(c, (-1.5, 1.3), (0, 0.9), (x, 1.25, x + 3.9, 4.9), (-1, 0, 1), (), "molar mass, first $M_\\mathrm{n}$ = 1" if k == 1 else "", "mass" if k == 0 else "", xl=("0.1", "1", "10"))
        xs = [-1.5 + 0.02 * j for j in range(141)]
        c.path([f(-1.5, 0), *[f(u, hill(10 ** u)) for u in xs], f(1.3, 0)], fill=tint(GREY, 0.7), color=GREY, width=0.8, closed=True)
        c.path([f(u, curve(10 ** u)) for u in xs], color=ONE, width=1.9)
        words(c, x + 1.95, 5.4, name)
    says(c, 13.2, 0.3, "computed")
