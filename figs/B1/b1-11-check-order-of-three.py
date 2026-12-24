"""B1, Chapter 11, fig:lip-order-of-three. Three substances fill a ball of radius 1 micrometre, against time in powers of ten."""

import math

import numpy as np
from _b1 import page
from _b1_11 import COLD, EDGE, HEAD, Frame, heading
from chb.figlib import FULL, figure

H = 2.7
THREE = (("X", 3.5e-2, HEAD, "solid"), ("Y", 4.0e-6, COLD, "dashed"), ("Z", 3.0e-11, EDGE, "solid"))


@figure("b1-11-check-order-of-three", size=(FULL, H), kind="graph",
        alt="The share inside from 0 to 100 percent against time from 10 to the minus 5 to 10 to the 8 seconds in powers of ten. Three curves with the same shape. X passes one half near 1 millisecond, Y near 6 seconds, Z near a million seconds.")
def f(c):
    page(c, FULL, H)
    g = Frame(c, (1.35, 1.45, 13.0, 5.7), (1e-5, 1e8), (0, 100), [10.0 ** e for e in range(-5, 9)], (0, 50, 100), "time, s", r"inside, \% of outside", log="x",
              xwords={10.0 ** e: "1" if e == 0 else rf"$10^{{{e}}}$" for e in range(-5, 9)})
    for name, p, ink, dash in THREE:
        tau = 1e-4 / (3 * p)
        g.curve(c, np.logspace(-5, 8, 261), lambda t, s=tau: 100 * (1 - math.exp(-t / s)), ink, 2.0, dash)
        heading(c, g(tau * 0.32, 60)[0] - 0.12, g(1, 60)[1], name, ink)
