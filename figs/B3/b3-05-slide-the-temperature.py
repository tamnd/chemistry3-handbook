"""B3, Chapter 5, fig:dmg-slide-temperature. The equation of Eyring with 23.4 kcal/mol, the number of a paper of 2016; the constant is that of data/B3/cold-and-warm/fetch.py. The moving figure is interactive/cold-slows-water."""

import math

import numpy as np
from _b3 import page, tint
from _b3_01 import plot
from _b3_05 import words
from chb.figlib import FULL, figure

DH, R = 23.4 * 4184, 8.314462618


def slower(t):
    """How many times slower than at 37 degrees Celsius."""
    a, b = 310.15, t + 273.15
    return a / b * math.exp(DH / R * (1 / b - 1 / a))


@figure("b3-05-slide-the-temperature", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A falling line over temperatures from minus 20 to 60 degrees Celsius. The scale counts how many times slower than at 37 degrees. Points: room at 20 degrees about 10, the fridge at 4 degrees about 100, ice at minus 20 degrees about 6300. Left of 0 degrees the line is dashed.")
def slide_the_temperature(c):
    page(c, FULL, 2.9)
    if not (100 < slower(4) < 106 and 6200 < slower(-20) < 6400 and abs(slower(37) - 1) < 1e-9):
        raise ValueError("the numbers of the text do not hold")
    at = plot(c, 1.7, 1.1, 11.3, 5.6, (-20, 60), (-1.4, 4), list(range(-20, 61, 10)), [-1, 0, 1, 2, 3, 4], "temperature in °C", "times slower than at 37 °C", ywords=["1/10", "1", "10", "100", "1000", "10 000"])
    c.polygon([at(-20, -1.4), at(0, -1.4), at(0, 4), at(-20, 4)], fill=tint("#0EA5E9", 0.9), color=None)
    for a, b, dash in ((-20, 0, "dashed"), (0, 60, "solid")):
        c.path([at(t, math.log10(slower(t))) for t in np.linspace(a, b, 60)], color="#1D4ED8", width=2.4, dash=dash)
    for t, name, dx, dy, pos in ((-20, "a freezer, 6300", 0.95, -0.05, "right"), (4, "a fridge, 100", 0.25, 0.25, "right"), (20, "a room, 10", 0.25, 0.25, "right"), (37, "a body, 1", 0.25, 0.25, "right")):
        p = at(t, math.log10(slower(t)))
        c.circle(p, 0.12, fill="#1D4ED8", color="white", width=0.8)
        words(c, p[0] + dx, p[1] + dy, name, pos)
    words(c, at(-10, -1)[0], at(-10, -0.95)[1], "ice", colour="mutedtext")
