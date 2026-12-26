"""O2, Chapter 13, fig:sug-turning. The dial against time for five mixtures of α- and β-glucose, from the end values and the rate of the text. interactive/turning-of-glucose has all mixtures."""

import numpy as np
from _o2_13 import ALPHA, BETA, CENTRE, GREY, Frame, page, say

from chb.figlib import FULL, figure

H = 2.7
LOW, HIGH, END, RATE = 18.7, 112.2, 52.7, 0.0146


@figure("o2-13-turning-of-glucose", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph of the dial against time in minutes with five curves. They start at 112 for pure α, at 80 for two thirds α, at 52.7 for 36 % α, at 40 and at 18.7 for pure β. After 300 minutes all are at 52.7. The curve that starts with 36 % α is a level line.")
def turning(c):
    page(c, FULL, H)
    f = Frame(c, (1.0, 1.05, 9.7, 6.1), (0, 360), (0, 120), range(0, 361, 60), range(0, 121, 20), "minutes", "specific rotation")
    t = np.linspace(0, 360, 160)
    for share, colour, words in ((1.0, ALPHA, r"100 \% α at the start"), (0.68, GREY, r"68 \%"), ((END - LOW) / (HIGH - LOW), CENTRE, r"36 \%: no change"), (0.18, GREY, r"18 \%"), (0.0, BETA, r"0 \%: all β")):
        start = LOW + share * (HIGH - LOW)
        c.path([tuple(f(a, END + (start - END) * np.exp(-RATE * a))) for a in t], color=colour, width=1.6)
        c.circle(f(0, start), 0.09, color=colour, width=0.8, fill=colour)
        y = f(0, start)[1]
        c.segment((9.95, y), (10.35, y), color=colour, width=1.6)
        say(c, 10.5, y, words, colour, "right")
