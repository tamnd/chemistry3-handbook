"""A3, front matter: the fourteen chapters, what each needs, and three ways through the book."""

import math

from _a3_14 import ANALYTE, INK, METAL, RIGHT, page, rect, tint, words
from chb.figlib import FULL, figure

CHAPTERS = ("Inside the Box", "Noise", "The Smallest Amount", "Build a Spectrometer", "Molecules that Absorb and Glow",
            "Atoms in Flames and Plasmas", "Infrared and Raman Instruments", "Paper and Thin Layers", "Gas and Liquid Chromatography",
            "Mass Spectrometers", "Electrodes and Sensors", "Sample Preparation", "Validation", "Choose Your Instrument")
PARTS = (("I  Signals", 1, 3, "#A16207"), ("II  Light", 4, 7, "#86198F"), ("III  Apart", 8, 11, "#1D4ED8"), ("IV  The whole", 12, 14, "#0F6868"))
NEEDS = ((1, 2), (2, 3), (3, 4), (2, 4), (8, 9), (9, 10), (3, 13), (12, 13), (13, 14))
WAYS = ((["the whole", "book"], range(1, 15), INK), (["I read", "reports"], (1, 3, 9, 12, 13, 14), ANALYTE), (["I build", "things"], (1, 2, 3, 4, 7, 11), RIGHT))


@figure("a3-00-chapter-graph", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A list of the fourteen chapters in four parts. Curves on the left join chapters: 1 to 2, 2 to 3, 2 and 3 to 4, 8 to 9, 9 to "
            "10, 3 and 12 to 13, and 13 to 14. Three columns of dots on the right are the three ways: the whole book, all chapters; I read "
            "reports, Chapters 1, 3, 9, 12, 13 and 14; I build things, Chapters 1, 2, 3, 4, 7 and 11.")
def chapter_graph(c):
    page(c, FULL, 3.4)
    y = {n: 7.35 - 0.54 * (n - 1) for n in range(1, 15)}
    for name, a, b, ink in PARTS:
        rect(c, 2.2, y[b] - 0.26, 13.45, y[a] + 0.26, tint(ink, 0.92), None)
        words(c, 13.3, (y[a] + y[b]) / 2, name, ink, "left")
    for a, b in NEEDS:
        mid, half, deep = (y[a] + y[b]) / 2, (y[a] - y[b]) / 2 - 0.05, 0.35 + 0.17 * (b - a)
        way = [(2.1 - deep * math.sin(t * math.pi / 40), mid + half * math.cos(t * math.pi / 40)) for t in range(41)]
        c.path(way[:-2], color=INK, width=1.0)
        c.arrow(way[-4], way[-1], color=INK, width=1.0)
    for n, name in enumerate(CHAPTERS, 1):
        words(c, 2.85, y[n], str(n), pos="left")
        words(c, 3.05, y[n], name, pos="right")
    for (head, those, ink), x in zip(WAYS, (8.65, 9.95, 11.2), strict=True):
        for j, t in enumerate(head):
            words(c, x, 8.35 - 0.4 * j, t, ink)
        c.segment((x, y[min(those)]), (x, y[max(those)]), color=METAL, width=0.8)
        for n in those:
            c.circle((x, y[n]), 0.13, fill=ink, color=ink, width=0.6)
