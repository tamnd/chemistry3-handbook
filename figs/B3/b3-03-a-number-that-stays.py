"""B3, Chapter 3, fig:pkg-number-stays. Two linked lines with the signs of their crossings, and the same lines after a loop of one was pushed over the other."""

import math

import numpy as np
from _b3 import DNA, PHOSPHORUS, page
from _b3_01 import words
from _b3_03 import signs, tangle, way
from chb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 400, endpoint=False) + 0.01


def pair(push):
    """The two lines; push moves the right side of the first one over the second one."""
    x = -0.95 + 1.45 * np.cos(T) + push * np.exp(-((np.angle(np.exp(1j * T)) / 0.62) ** 4))
    one = np.stack([x, 1.45 * np.sin(T), 0 * T + 0.0], axis=1)
    near = np.exp(-((np.angle(np.exp(1j * T)) / 0.7) ** 4))
    one[:, 2] += 3 * near * (push > 0)
    two = np.stack([0.95 + 1.45 * np.cos(-T), 1.45 * np.sin(-T), 0.8 * np.sin(-T)], axis=1)
    return one, two


@figure("b3-03-a-number-that-stays", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Left: two linked rings with two crossings, both plus one. Half of two is one. Right: a loop of the first ring is pushed over the second. There are four crossings, three with plus one and one with minus one, and half of the sum is one again.")
def stays(c):
    page(c, FULL, 2.0)
    for x, push, n, text in ((3.2, 0.0, 2, r"$(1+1)/2 = 1$"), (9.5, 2.75, 4, r"$(1+1+1-1)/2 = 1$")):
        one, two = pair(push)
        def at(p, x=x):
            return x + p[0], 2.95 + p[1]
        marks = tangle(c, [(one, DNA), (two, PHOSPHORUS)], at, width=2.8)
        if len(marks) != n or sum(m[-1] for m in marks) != 2:
            raise ValueError(f"{len(marks)} crossings with the sum {sum(m[-1] for m in marks)}")
        way(c, one, 195, at, DNA)
        way(c, two, 290, at, PHOSPHORUS)
        signs(c, marks, 0.42, {k: (90 if m[4][1] > 3.6 else -90 if m[4][1] < 2.3 else 40 if m[4][1] > 2.95 else -40) for k, m in enumerate(marks)})
        words(c, x, 0.55, text)
