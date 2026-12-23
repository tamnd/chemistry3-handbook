"""A1, Chapter 2, fig:sep-field. The strip of the seven verbs with prepare and separate in colour, and what the two mean."""

from _a1 import strip
from _a1_02 import ANALYTE, GREY, MATRIX, STRUT, W, WATER, cup, go, grain, lines, page

import numpy as np

from chb.figlib import FULL, figure

H = 1.75


@figure("a1-02-field-prepare", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A strip of seven fields: ask, sample, prepare, separate, measure, compare, tell. Prepare and separate are in colour. Below prepare, a grain with blue dots "
            "becomes a clear liquid with the same number of blue dots. Below separate, a liquid with blue dots and grey squares becomes one with blue dots only.")
def field(c):
    page(c, FULL, H)
    at = strip(c, 0.1, W - 0.3, 3.95, lit=("prepare", "separate"))
    rng = np.random.default_rng(5)
    c.path([(at["prepare"], 3.55), (at["prepare"], 3.2), (3.2, 3.2), (3.2, 2.95)], color=ANALYTE, width=0.9)
    c.path([(at["separate"], 3.55), (at["separate"], 3.2), (10.0, 3.2), (10.0, 2.95)], color=ANALYTE, width=0.9)
    grain(c, 1.35, 1.7, 0.95, rng, width=1.0)
    spots = ((-0.4, 0.3), (0.1, 0.45), (0.45, 0.05), (-0.1, -0.05), (-0.5, -0.25), (0.15, -0.5))
    for u, v in spots:
        c.circle((1.35 + u, 1.7 + v), 0.1, n=20, fill=ANALYTE, color=None)
    go(c, (2.6, 1.7), (3.75, 1.7))
    cup(c, 5.0, 0.85, w=1.9, h=1.7, level=0.75, colour=WATER)
    six = ((-0.5, 0.3), (-0.15, 0.9), (0.2, 0.35), (0.55, 0.8), (-0.55, 1.0), (0.6, 0.25))
    for u, v in six:
        c.circle((5.0 + u, 0.85 + v), 0.1, n=20, fill=ANALYTE, color=None)
    assert len(spots) == len(six)
    for x in (8.4, 11.7):
        cup(c, x, 0.85, w=1.9, h=1.7, level=0.75, colour=WATER)
        for u, v in six:
            c.circle((x + u, 0.85 + v), 0.1, n=20, fill=ANALYTE, color=None)
    for u, v in ((-0.3, 0.6), (0.25, 0.95), (0.45, 0.52), (-0.05, 0.2)):
        c.polygon([(8.4 + u - 0.09, 0.85 + v - 0.09), (8.4 + u + 0.09, 0.85 + v - 0.09), (8.4 + u + 0.09, 0.85 + v + 0.09), (8.4 + u - 0.09, 0.85 + v + 0.09)], fill=MATRIX, color=None)
    go(c, (9.5, 1.7), (10.6, 1.7))
    c.text((3.2, 0.35), STRUT + "\\emph{all of it} into the solution", color=ANALYTE)
    c.text((10.05, 0.35), STRUT + "\\emph{nobody else} answers", color=ANALYTE)
    assert GREY and lines
