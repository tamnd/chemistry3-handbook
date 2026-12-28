"""M3, Chapter 3: the opening, the four questions, and what stands in the four letters."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m3_03 import (
    BLUE,
    CLAY,
    EDGE,
    GREY,
    RED,
    SEA,
    SHORE,
    SOFT,
    VIOLET,
    bar,
    bold,
    box,
    ce,
    cell,
    computed,
    foot,
    page,
    panel,
    pattern,
    rows,
    say,
    scan,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def plate(c, x, y, w, d=0.5, h=0.18):
    """A white plate that lies on a table, seen from a little above, with its front corner at (x, y)."""
    top = [(x, y + h), (x + w, y + h), (x + w + d, y + h + 0.75 * d), (x + d, y + h + 0.75 * d)]
    c.path([(x, y), (x + w, y), (x + w + d, y + 0.75 * d), (x + w + d, y + h + 0.75 * d), (x + d, y + h + 0.75 * d), (x, y + h)], color=EDGE, width=1.0, closed=True, fill="#E2E8F0")
    c.path(top, color=EDGE, width=1.0, closed=True, fill="white")
    c.segment((x + w, y), (x + w, y + h), color=EDGE, width=1.0)
    c.segment((x + w, y + h), top[2], color=EDGE, width=1.0)


@figure("m3-03-opening-four-answers-no-name", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="On the left a white plate on a table, 2 cm wide, with a question mark on it. On the right four letters: a row of thin lines, a grey "
            "picture of grains with bright rims, a mass that stays level up to 1000 degrees Celsius, and two peaks, a low one and a high one.")
def opening(c):
    page(c, FULL, 3.0)
    c.segment((0.1, 2.72), (3.9, 2.72), color=SHORE, width=1.2)
    plate(c, 0.45, 2.75, 2.4, d=0.75, h=0.3)
    say(c, 2.05, 3.33, r"\large ?")
    c.arrow((1.6, 2.35), (0.45, 2.35), color=GREY, width=0.8)
    c.arrow((1.6, 2.35), (2.85, 2.35), color=GREY, width=0.8)
    say(c, 1.65, 2.02, "2 cm")
    rows(c, 1.95, 5.0, ["a plate", "without a label"])
    at = {1: (4.3, 3.95), 2: (9.0, 3.95), 3: (4.3, 0.15), 4: (9.0, 0.15)}
    for k, (x, y) in at.items():
        panel(c, x, y, x + 4.3, y + 3.5, f"Letter {k}")
    f = foot(c, (4.6, 4.55, 8.3, 6.6), 20, 70, (), words="")
    pattern(c, f, computed(), CLAY, wide=0.7)
    say(c, 6.45, 4.3, "angle")
    scan(c, 9.35, 4.25, 12.95, 6.75, 0.62, seed=4, holes=5)
    f = ph.Frame(c, (0, 1000), (0, 1.25), box=(5.2, 0.85, 8.2, 2.7))
    f.axes("", "", xticks=(), yticks=(), grid=False, over=0.1)
    c.path(f.pts([0, 1000], [1, 1]), color=CLAY, width=2.0)
    say(c, 6.7, 0.5, r"up to 1000 °C")
    say(c, 5.3, 2.62, "mass", pos="right")
    f = foot(c, (9.4, 0.85, 12.8, 2.75), 0.1, 2.3, (), words="")
    pattern(c, f, [(0.525, 0.5), (1.487, 1.0)], GREY, wide=0.12, noise=0.035)
    say(c, 11.1, 0.5, "energy")


@figure("m3-03-question-to-instrument", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A tree from left to right. The question what is this splits into five. Which crystal goes to the lines of a powder and gives a cell "
            "or a hill. Which elements goes to X-ray lines and gives names. What shape goes to the electron microscope and gives grains and "
            "holes. What does heat do goes to the balance in an oven and gives how much leaves. Does it do its job goes to a test of the job, "
            "and none of the four instruments answers it.")
def tree(c):
    page(c, FULL, 3.0)
    say(c, 5.05, 7.25, bold("question"))
    say(c, 8.55, 7.25, bold("instrument"))
    say(c, 12.0, 7.25, bold("answer"))
    box(c, 0.1, 3.3, 2.5, 4.5, ["What", "is this?"], fill=SOFT)
    table = [("Which crystal?", ["lines of", "a powder"], ["a cell,", "or a hill"], CLAY), ("Which elements?", ["X-ray lines"], ["names"], SEA),
             ("What shape?", ["electron", "microscope"], ["grains,", "holes"], BLUE), ("What does heat do?", ["balance", "in an oven"], ["how much", "leaves"], VIOLET),
             ("Does it do its job?", ["a test", "of the job"], ["none of", "the four"], RED)]
    for k, (ask, tool, tells, hue) in enumerate(table):
        y = 6.35 - 1.36 * k
        last = k == 4
        c.path([(2.5, 3.9), (3.0, 3.9), (3.0, y), (3.4, y)], color=GREY, width=0.9, dash="dashed" if last else "solid")
        box(c, 3.4, y - 0.42, 6.75, y + 0.42, ask, hue=hue, fill=tint(hue, 0.9))
        c.arrow((6.75, y), (7.25, y), color=GREY, width=0.9)
        box(c, 7.25, y - 0.52, 9.95, y + 0.52, tool, hue=hue, dash="dashed" if last else "solid")
        c.arrow((9.95, y), (10.5, y), color=GREY, width=0.9)
        rows(c, 12.0, y + 0.2 * (len(tells) - 1), tells, step=0.4)


@figure("m3-03-three-views-alumina", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three panels. In the first the white plate on a table, 2 cm wide. In the second grey grains with bright rims, with a bar of 5 "
            "micrometres. In the third a tall cell with layers of oxygen and aluminium between them, and the formula Al2O3.")
def three(c):
    page(c, FULL, 2.35)
    for k, title in enumerate(("What you see", "Some micrometres", "What chemists write")):
        panel(c, 0.05 + 4.5 * k, 0.1, 4.4 + 4.5 * k, 5.85, title)
    c.segment((0.35, 2.25), (4.1, 2.25), color=SHORE, width=1.2)
    plate(c, 0.65, 2.28, 2.4, d=0.8, h=0.3)
    c.arrow((1.8, 1.8), (0.65, 1.8), color=GREY, width=0.8)
    c.arrow((1.8, 1.8), (3.05, 1.8), color=GREY, width=0.8)
    say(c, 1.85, 1.42, "2 cm")
    scan(c, 4.85, 0.5, 8.6, 5.0, 0.9, seed=8, holes=6)
    bar(c, 5.1, 0.72, 1.0, "5 µm")
    cell(c, 10.3, 2.75, 0.245, turn=20, tilt=9)
    say(c, 12.4, 3.4, ce("Al2O3"))
    c.circle((11.75, 2.45), 0.15, fill=tint(CLAY, 0.62), color=CLAY, width=0.8)
    say(c, 12.0, 2.45, "oxygen", pos="right")
    c.circle((11.75, 1.95), 0.1, fill="#94A3B8", color=EDGE, width=0.8)
    say(c, 12.0, 1.95, "Al", pos="right")


@figure("m3-03-scale-of-each-instrument", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A line of lengths from 10 picometres to 1 centimetre, each step a factor of ten. The eye tells things apart from a tenth of a "
            "millimetre on, the light microscope from a quarter of a micrometre, a scan with electrons from about 2 nanometres, a picture "
            "through a thin piece from about 0.1 nanometres. The bar of diffraction is striped, from 0.05 to 5 nanometres, and says distances, no picture.")
def scale(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (-11, -2), (0, 5), box=(3.35, 1.45, 13.1, 6.3))
    for k, name in zip(range(-11, -1), ("10 pm", "", "1 nm", "", "100 nm", "", r"10 µm", "", "1 mm", "")):
        c.segment(f(k, 0), f(k, 5), color="#CBD5E1", width=0.6)
        if name:
            say(c, *(f(k, 0) + np.array([0, -0.3])), name)
    c.segment(f(-11, 0), f(-2, 0), color="ink", width=0.8)
    table = [("eye", -4, GREY), ("light microscope", np.log10(0.24e-6), SEA), ("scan", np.log10(2e-9), BLUE), ("thin piece", -10, VIOLET)]
    for k, (name, low, hue) in enumerate(table):
        y = 4.5 - k
        p, q = f(low, y - 0.27), f(-2, y + 0.27)
        c.rounded_rect(p[0], p[1], q[0], q[1], 0.04, color=hue, width=1.0, fill=tint(hue, 0.75))
        c.segment((p[0], p[1]), (p[0], q[1]), color=hue, width=2.6)
        say(c, 3.15, (p[1] + q[1]) / 2, name, pos="left")
    p, q = f(np.log10(5e-11), 0.23), f(np.log10(5e-9), 0.77)
    c.rounded_rect(p[0], p[1], q[0], q[1], 0.04, color=CLAY, width=1.0, fill="white")
    for x in np.arange(p[0] + 0.1, q[0] - 0.02, 0.16):
        c.segment((x, p[1]), (x, q[1]), color=CLAY, width=0.7)
    say(c, 3.15, (p[1] + q[1]) / 2, "diffraction", pos="left")
    say(c, q[0] + 0.15, (p[1] + q[1]) / 2, "distances of planes, no picture", pos="right")
    for size, name in ((3e-10, "ions"), (5e-6, "grains")):
        x = f(np.log10(size), 0)[0]
        c.arrow((x, 0.62), (x, 0.95), color=EDGE, width=0.9)
        say(c, x, 0.35, name)


@figure("m3-03-check-sort-questions", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A table with five questions on the left and four empty columns: lines of a powder, X-ray lines of the elements, picture, and balance in an oven.")
def sort(c):
    page(c, FULL, 2.35)
    x = [0.05, 6.1, 7.9, 9.75, 11.55, 13.4]
    y = [0.1 + 0.88 * k for k in range(6)]
    for k in range(6):
        c.segment((x[0], y[k]), (x[-1], y[k]), color=SHORE, width=0.8)
    for u in x:
        c.segment((u, y[0]), (u, 5.75), color=SHORE, width=0.8)
    c.segment((x[0], 5.75), (x[-1], 5.75), color=SHORE, width=0.8)
    for k, words in enumerate((["lines of", "a powder"], ["elements"], ["picture"], ["balance", "in an oven"])):
        rows(c, (x[k + 1] + x[k + 2]) / 2, 5.12 + 0.2 * (len(words) - 1), words, step=0.4)
    for k, words in enumerate(("1. Quartz, or ground glass?", "2. Is there iron in the grey specks?", "3. Larger grains at the edge?", "4. How much water leaves this clay?", "5. Does it hold 20,000 volts?")):
        say(c, 0.2, y[5 - k] - 0.44, words, pos="right")
