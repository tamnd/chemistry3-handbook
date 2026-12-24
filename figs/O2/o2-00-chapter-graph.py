"""O2, How to use this book, fig:o2-chapter-graph. The fifteen chapters, what each one uses, and the three ways through them.

The uses are those of docs/plan/volumes/O2.md, Section 3.1. An arrow that follows from two others is left out: Chapter 14 uses 2 and 3 too,
but they stand before 5 and 12. The program tests this list against the arrows that it draws."""

from _o2 import RIGHT, STRUT, page, tint
from _o2_ideas import GREY, link

from chb.figlib import FULL, figure

H = 3.45
NAMES = {1: "four moves", 2: "addition", 3: "nitrogen", 4: "C and $\\mathrm{H^{-}}$", 5: "acyl groups", 6: "alpha carbon", 7: "aldol, Claisen", 8: "the far end",
         9: "benzene", 10: "on the ring", 11: "other ways", 12: "amines", 13: "sugars", 14: "peptides"}
X = (1.2, 3.6, 6.0, 8.4, 10.8)
UP, ATTACK, BESIDE, RING = 7.85, 6.15, 4.45, 2.75
AT = {13: (X[1], UP), 12: (X[3], UP), 14: (X[4], UP), 6: (X[1], BESIDE), 7: (X[3], BESIDE), 8: (X[4], BESIDE), 9: (X[0], RING), 10: (X[1], RING), 11: (X[2], RING)}
AT.update({k + 1: (x, ATTACK) for k, x in enumerate(X)})
ARROWS = [(1, 2), (2, 3), (3, 4), (4, 5), (2, 13), (3, 12), (5, 12), (12, 14), (5, 14), (1, 6), (6, 7), (5, 7), (7, 8), (9, 10), (10, 11)]
DASHED = [(3, 7)]
USES = {7: (3, 5, 6), 8: (6, 7), 12: (3, 5), 13: (2,), 14: (2, 5, 12)}
SOON = (1, 2, 3, 5, 6, 7, 12, 13, 14)
GREEN, BROWN = RIGHT, "#B45309"


def before(n):
    """All chapters that stand before n on some way of arrows."""
    out = set()
    for a, b in ARROWS + DASHED:
        if b == n:
            out |= {a} | before(a)
    return out


for n, used in USES.items():
    assert set(used) <= before(n), n


@figure("o2-00-chapter-graph", size=(FULL, H), aspect="auto", kind="map",
        alt="Fifteen boxes with arrows. The second row has Chapters 1 to 5, one after the other. Below it Chapter 1 leads to 6, then 7 and 8, and Chapter 5 leads to 7 too. A dashed arrow goes from 3 to 7. "
            "Above, 2 leads to 13, 3 and 5 lead to 12, and 5 and 12 lead to 14. In the lowest row 9, 10 and 11 follow each other, in brown frames. A tall box on the right is Chapter 15, and all rows lead to it. "
            "A green dot marks the way biology soon: 1, 2, 3, 5, 6, 7, 12, 13 and 14.")
def graph(c):
    page(c, FULL, H)
    w, h = 1.98, 0.98
    c.rounded_rect(12.3, RING - h / 2, 13.4, UP + h / 2, 0.12, color=GREY, width=1.2, fill=tint(GREY, 0.92))
    for k, t in enumerate(("15", "the", "second", "map")):
        c.text((12.85, 5.9 - 0.42 * k), STRUT + (r"\textbf{15}" if t == "15" else t), gap=0)
    boxes = {n: (*p, w, h) for n, p in AT.items()}
    for a, b in ARROWS:
        link(c, boxes[a], boxes[b], colour="ink")
    for a, b in DASHED:
        link(c, boxes[a], boxes[b], colour="ink", dash="dashed")
    for n in (14, 5, 8, 11):
        x, y = AT[n]
        c.arrow((x + w / 2 + 0.05, y), (12.25, y), color="muted", width=0.9)
    for n, (x, y) in AT.items():
        first = n in (9, 10, 11)
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=BROWN if first else GREY, width=1.6 if first else 0.8, fill=tint(GREEN, 0.86) if n in SOON else "white")
        c.text((x, y + 0.2), STRUT + r"\textbf{" + str(n) + "}", gap=0)
        c.text((x, y - 0.23), STRUT + NAMES[n], gap=0)
        if n in SOON:
            c.circle((x + w / 2 - 0.2, y + h / 2 - 0.2), 0.09, color=None, fill=GREEN)
    c.circle((0.35, 1.55), 0.09, color=None, fill=GREEN)
    c.text((0.6, 1.55), STRUT + "biology soon: the green boxes with a dot, in the order of their numbers", pos="right", gap=0)
    c.rounded_rect(0.2, 0.93, 0.5, 1.13, 0.04, color=BROWN, width=1.6, fill="white")
    c.text((0.6, 1.03), STRUT + "the ring first: the brown frames, then Chapter 1 and the rest", pos="right", gap=0)
    c.segment((0.15, 0.51), (0.52, 0.51), color="ink", width=0.9, dash="dashed")
    c.text((0.6, 0.51), STRUT + "only one section of Chapter 7 needs Chapter 3", pos="right", gap=0)
