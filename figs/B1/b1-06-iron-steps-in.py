"""B1, Chapter 6, fig:hbn-iron-steps. The iron, its histidine and the oxygen from the side, to scale: means of 2DN2 and of 2DN1."""

import math

import numpy as np
from _b1 import page
from _b1_06 import BLUE, BRIGHT, IRON, haem_frame, spot, words
from chb.figlib import FULL, figure

H = 2.7
K = 0.9                         # cm for 1 Å


def heights(entry, chains):
    """Means over the chains: how far the iron and the nitrogen atom of the histidine lie from the plane of the four N, in Å, up = towards the seat."""
    rows = []
    for ch in chains:
        mid, _, _, up = haem_frame(entry, ch)
        his = {"A": 87, "C": 87, "B": 92, "D": 92}[ch]
        rows.append([np.dot(p - mid, up) for p in (spot("near-iron", entry, ch, "FE", "HEM"), spot("near-iron", entry, ch, "NE2", "HIS", his))])
    return np.mean(rows, axis=0)


WITHOUT, WITH = heights("2DN2", "ABCD"), heights("2DN1", "AB")
assert round(WITHOUT[0], 2) == -0.34 and round(WITH[0], 2) == -0.01


@figure("b1-06-iron-steps-in", size=(FULL, H), kind="structure",
        alt="Two drawings of the haem from the side as a line with a nitrogen atom on each side. Left, without oxygen: the iron stands 0.34 angstrom below the line and the histidine under it. Right, with oxygen: the iron lies in the line, a leaning oxygen molecule stands on it, and the histidine has moved up by the same distance.")
def f(c):
    page(c, FULL, H)
    y0 = 3.8
    for x, (fe, n), name in ((2.95, WITHOUT, "without oxygen"), (10.1, WITH, "with oxygen")):
        c.segment((x - 2.5, y0), (x + 2.5, y0), color="#9F1239", width=3.0)
        iron, his = (x, y0 + K * fe), (x, y0 + K * n)
        for s in (-1, 1):
            c.segment(iron, (x + s * K * 2.0, y0), color="muted", width=1.2)
        c.segment(iron, his, color="ink", width=1.8)
        ring = [(x + 0.62 * math.sin(t), his[1] - 0.62 + 0.62 * math.cos(t)) for t in (2 * math.pi * k / 5 for k in range(5))]
        c.polygon(ring, color="ink", width=1.6, fill="white")
        if name == "with oxygen":
            o = (x, iron[1] + K * 1.80)
            t = math.radians(119)
            q = (o[0] + K * 1.23 * math.sin(t), o[1] - K * 1.23 * math.cos(t))
            c.segment(iron, o, color="ink", width=1.8)
            c.segment(o, q, color="ink", width=2.4)
            for p in (o, q):
                c.circle(p, 0.3, fill=BRIGHT, color="white", width=0.7)
                c.label(p, r"\mathrm{O}", pos="center", color="white")
        for s in (-1, 1):
            c.circle((x + s * K * 2.0, y0), 0.24, fill=BLUE, color="white", width=0.7)
            c.label((x + s * K * 2.0, y0), r"\mathrm{N}", pos="center", color="white")
        c.circle(his, 0.24, fill=BLUE, color="white", width=0.7)
        c.label(his, r"\mathrm{N}", pos="center", color="white")
        c.circle(iron, 0.33, fill=IRON, color="white", width=0.7)
        c.label(iron, r"\mathrm{Fe}", pos="center", color="white")
        words(c, (x + 0.7, his[1] - 0.6), "histidine", "right")
        words(c, (x - 2.6, 6.4), name, "right", "ink")
        if name == "without oxygen":
            c.helper((x + 0.35, iron[1]), (x + 2.8, iron[1]))
            c.segment((x + 2.5, y0), (x + 2.8, y0), color="muted", width=0.6)
            words(c, (x + 2.8, (y0 + iron[1]) / 2), "0.34 Å", "right", IRON)
        else:
            words(c, (x + 2.6, y0), "ring", "above left", "#9F1239", gap=6)
