"""T6, Chapter 8, Section 7. What the model says for the seven portions."""

from _t6 import mark, page, plot, rect, says, tint, words
from _t6_08 import BAG, BED, FULL, figure, same

H = 2.9
for _v, _p in zip(BED, (0.003, 0.148, 0.432, 0.302, 0.094, 0.018, 0.002), strict=True):
    same(_v, _p, 3)


@figure("t6-08-lab-row-of-cups", size=(FULL, H), kind="graph",
        alt="Colour of each portion, as a share of the colour that went in, against the number of the portion from one to seven. The computed values are 0, 0.15, 0.43, 0.30, 0.09, 0.02 and 0. Thin lines mark the four cups for comparing, one, a half, a quarter and an eighth. The upper part is empty for your own points.")
def way(c):
    page(c, FULL, H)
    names = {0: "0", 0.125: "1/8", 0.25: "1/4", 0.5: "1/2", 1: "1"}
    at = plot(c, (1.4, 1.75, 11.9, 5.9), (0.4, 7.6), (0, 1), range(1, 8), tuple(names), "portion", "colour, as a share of the pulse", grid=True, ytick=lambda v: names[v])
    for i, v in enumerate(BED, 1):
        (a, b), (d, e) = at(i - 0.36, 0), at(i + 0.36, v)
        rect(c, a, b, d, e, colour=BAG, width=0.9, fill=tint(BAG, 0.8))
        mark(c, *at(i, v), colour=BAG)
        words(c, at(i, v)[0], at(i, v)[1] + 0.33, f"{v:.2f}")
    words(c, 8.9, 4.9, "room for your points", colour="mutedtext")
    says(c, 13.3, 0.35, "computed from a model: eight small tanks that hold 60 mL")
