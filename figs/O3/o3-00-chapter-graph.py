"""O3, front matter: the fourteen chapters, what each needs, and three ways through the book."""

import math

from _o3_14_draw import CENTRE, FULL, GREY, IN, figure, page, tint, words

CHAPTERS = ("What Counts as Evidence", "Bond Energies and Strain", "Conformation and Hyperconjugation", "Acidity in Any Solvent",
            "Rate Laws and Hidden Steps", "Transition States", "The Hammett Equation", "Isotopes as Spies", "The Curtin-Hammett Principle",
            "Nucleophiles on One Scale", "Solvents and Ion Pairs", "Catalysis by Acids, Bases and Neighbours", "Dynamics Beyond the Hill",
            "A Case in Full")
PARTS = (("I", 1, 4, "#A16207"), ("II", 5, 6, "#86198F"), ("III", 7, 10, "#1D4ED8"), ("IV", 11, 12, "#0F6868"), ("V", 13, 14, "#B45309"))
INKS = {9: "#1D4ED8", 11: "#6B7280", 12: "#0F6868", 13: "#86198F", 14: "#B45309"}
NEEDS = ((5, 9), (6, 9), (5, 11), (5, 12), (7, 12), (6, 13), (8, 14), (9, 14), (11, 14))
WAYS = ((["the whole", "book"], range(1, 15), GREY), (["I read", "papers"], (1, 5, 7, 8, 9, 14), IN), (["Bio-", "chemistry"], (1, 4, 5, 8, 12), CENTRE))


@figure("o3-00-chapter-graph", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A list of the fourteen chapters in five parts. Curves on the left join chapters: 5 and 6 to 9, 5 to 11, 5 and 7 to 12, 6 to "
            "13, and 8, 9 and 11 to 14. Three columns of dots on the right are the three ways: the whole book, all chapters; I read papers, "
            "Chapters 1, 5, 7, 8, 9 and 14; Biochemistry, Chapters 1, 4, 5, 8 and 12.")
def chapter_graph(c):
    page(c, FULL, 3.4)
    y = {n: 7.35 - 0.54 * (n - 1) for n in range(1, 15)}
    for name, a, b, ink in PARTS:
        c.polygon([(2.0, y[b] - 0.26), (13.45, y[b] - 0.26), (13.45, y[a] + 0.26), (2.0, y[a] + 0.26)], fill=tint(ink, 0.92), color=None)
        words(c, 13.0, (y[a] + y[b]) / 2, name, ink)
    for a, b in NEEDS:
        mid, half, deep = (y[a] + y[b]) / 2, (y[a] - y[b]) / 2 - 0.05, 0.16 + 0.215 * (b - a)
        way = [(1.93 - deep * math.sin(t * math.pi / 40), mid + half * math.cos(t * math.pi / 40)) for t in range(41)]
        c.path(way[:-2], color=INKS[b], width=1.0)
        c.arrow(way[-4], way[-1], color=INKS[b], width=1.0)
    for n, name in enumerate(CHAPTERS, 1):
        words(c, 2.65, y[n], str(n), pos="left")
        words(c, 2.85, y[n], name, pos="right")
    for (head, those, ink), x in zip(WAYS, (9.75, 11.0, 12.25), strict=True):
        for j, t in enumerate(head):
            words(c, x, 8.35 - 0.4 * j, t, ink)
        c.segment((x, y[min(those)]), (x, y[max(those)]), color="muted", width=0.8)
        for n in those:
            c.circle((x, y[n]), 0.13, fill=ink, color=ink, width=0.6)
