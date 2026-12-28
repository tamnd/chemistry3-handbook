"""I3, Chapter 9: the sheet of the card lab, the picture of the summary and the one of a problem. fig:slk-cards, fig:slk-summary,
fig:slk-problem-solvents."""

from _i3 import CARBON, CHLORINE, EDGE, GIFT, METAL, SHORE, SOFT, bold, ce, page, say
from _i3_09 import words
from chb.figlib import FULL, figure, tint


@figure("i3-09-cards-that-swap", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="On the left twenty circles in four rows of five, each with two empty squares. On the right the forty squares of paper, twenty with R and twenty with X.")
def cards(c):
    page(c, FULL, 2.5)
    for k in range(20):
        x, y = 0.95 + 1.55 * (k % 5), 5.55 - 1.35 * (k // 5)
        c.circle((x, y), 0.6, fill=SOFT, color=EDGE, width=1.2)
        for s in (-0.24, 0.24):
            c.rounded_rect(x + s - 0.2, y - 0.2, x + s + 0.2, y + 0.2, 0.02, fill="white", color=SHORE, width=0.8, dash="dashed")
    for k in range(40):
        kind = "R" if k < 20 else "X"
        x, y = 8.95 + 0.45 * (k % 10), (5.85 if k < 20 else 4.0) - 0.62 * ((k % 20) // 10)
        hue = CARBON if kind == "R" else CHLORINE
        c.rounded_rect(x - 0.19, y - 0.19, x + 0.19, y + 0.19, 0.02, fill=tint(hue, 0.7), color=hue, width=0.9)
        c.label((x, y), rf"\mathrm{{{kind}}}", pos="center", gap=0, size="small")
    say(c, 11.0, 2.55, "twenty with R, twenty with X")
    say(c, 11.0, 1.85, "two squares into each circle")
    say(c, 4.05, 0.45, "twenty circles for twenty magnesium atoms")


@figure("i3-09-summary-label-and-particle", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A table with three rows. CH3Li: a cube of four in the solid, cubes also in ether. Zn(CH3)2: single lines in both. RMgX: one unit with two ethers in a crystal, a "
            "moving mixture in solution. Each label is good for sums.")
def summary(c):
    page(c, FULL, 2.0)
    cells = ((ce("CH3Li"), ("cubes of four,", "joined to each other"), ("cubes of four", "in an ether"), ("how much carbon", "and lithium")),
             (ce("Zn(CH3)2"), ("single lines", "of three atoms"), ("single, with room", "for two guests"), ("sums, and the", "particle too")),
             (ce("RMgX"), ("one unit with two", "ethers, or a pair"), ("three kinds that", "change, and pairs"), ("sums and", "products")))
    edges = (0.1, 2.2, 6.0, 9.8, 13.4)
    c.rounded_rect(edges[0], 4.25, edges[-1], 4.95, 0.05, color=None, fill=tint(SHORE, 0.72))
    for k, t in enumerate(("label", "in the crystal", "in solution", "good for")):
        say(c, (edges[k] + edges[k + 1]) / 2, 4.6, bold(t))
    for i, row in enumerate(cells):
        y = 3.55 - 1.38 * i
        say(c, (edges[0] + edges[1]) / 2, y, row[0])
        for k, lines in enumerate(row[1:]):
            words(c, (edges[k + 1] + edges[k + 2]) / 2, y + 0.22, lines, step=0.46)
        c.segment((edges[0], y - 0.69), (edges[-1], y - 0.69), color=SHORE, width=0.7)


@figure("i3-09-problem-two-solvents", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Three bars of one length. A: 90 percent RMgX, 5 R2Mg, 5 MgX2. B: 50, 25 and 25. C: 80, 10 and 10.")
def solvents(c):
    page(c, FULL, 1.75)
    x0, k = 1.0, 0.12
    for i, (name, parts) in enumerate((("A", (90, 5, 5)), ("B", (50, 25, 25)), ("C", (80, 10, 10)))):
        y, x = 3.0 - 0.95 * i, x0
        say(c, 0.5, y, bold(name))
        for p, hue in zip(parts, (METAL, CARBON, CHLORINE), strict=True):
            c.rounded_rect(x, y - 0.32, x + k * p, y + 0.32, 0.02, color=hue, width=1.0, fill=tint(hue, 0.5 if hue == METAL else 0.8 if hue == CARBON else 0.7))
            say(c, x + k * p / 2, y, str(p))
            x += k * p
    for x, t, hue in ((1.2, "RMgX", METAL), (5.2, "R2Mg", CARBON), (9.2, "MgX2", CHLORINE)):
        c.rounded_rect(x, 3.75, x + 0.35, 4.1, 0.02, color=hue, width=1.0, fill=tint(hue, 0.5 if hue == METAL else 0.8 if hue == CARBON else 0.7))
        say(c, x + 0.5, 3.92, ce(t), pos="right")
    say(c, 7.0, 0.3, "percent of the magnesium", color="mutedtext")
