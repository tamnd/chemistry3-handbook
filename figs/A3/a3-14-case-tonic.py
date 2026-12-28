"""A3, Chapter 14: case tonic."""

import math

from _a3_14 import ANALYTE, INK, RIGHT, WATER, Graph, bottle, page, rect, words
from chb.figlib import FULL, figure


@figure("a3-14-case-tonic", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A bottle of tonic water, a flask with one part of the drink in 25 parts, a glass that glows blue beside a lamp, and a "
            "line of standards. The glow of the sample is read back on the line as 2.8 milligrams per litre. An arrow below leads "
            "back with the factor 25 to 70 milligrams per litre.")
def case_tonic(c):
    page(c, FULL, 2.6)
    bottle(c, 1.1, 2.6, 1.15)
    words(c, 1.1, 2.05, "the drink")
    c.path([(3.75, 5.0), (3.75, 4.0), (3.0, 2.6), (4.8, 2.6), (4.05, 4.0), (4.05, 5.0)], color=INK, width=1.2)
    c.polygon([(3.03, 2.63), (4.77, 2.63), (4.36, 3.4), (3.44, 3.4)], fill=WATER, color=None)
    words(c, 3.9, 2.05, "1 part in 25")
    rect(c, 6.75, 2.6, 7.65, 4.6, "#93C5FD", INK, 1.2)
    for a in (-40, 0, 40):
        q = math.radians(a)
        c.arrow((7.2 + 0.6 * math.cos(q), 3.6 + 0.6 * math.sin(q) * 1.6), (7.2 + 1.15 * math.cos(q), 3.6 + 1.15 * math.sin(q) * 1.4), color=ANALYTE, width=1.2)
    c.arrow((5.75, 3.6), (6.65, 3.6), color="#86198F", width=1.8)
    words(c, 6.1, 4.0, "UV", "#86198F")
    words(c, 7.2, 2.05, "the glow")
    for x in (2.05, 4.95):
        c.arrow((x, 3.6), (x + 0.6, 3.6), color="ink", width=1.1)
    g = Graph(c, (0, 5), (0, 5), (9.6, 2.6, 3.4, 2.9), [0, 5], [], "", "glow")
    c.segment(g(0, 0), g(5, 4.75), color=ANALYTE, width=1.5)
    for v in (1, 2, 3, 4, 5):
        c.circle(g(v, 0.95 * v), 0.08, fill=ANALYTE, color=ANALYTE, width=0.5, layer=3)
    c.path([g(0, 2.66), g(2.8, 2.66), g(2.8, 0)], color=RIGHT, width=1.2, dash="dashed")
    words(c, g(2.8, 0)[0], 2.28, "2.8", RIGHT)
    words(c, 11.3, 1.83, "quinine, mg/L")
    c.arrow((11.0, 1.2), (1.2, 1.2), color=RIGHT, width=1.6)
    words(c, 6.1, 0.7, "back: 2.8 mg/L times 25 is 70 mg/L", RIGHT)
