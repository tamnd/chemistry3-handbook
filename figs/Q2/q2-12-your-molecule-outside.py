"""Q2, Chapter 12, fig:err-outside. The 74 molecules by their size and their O and N atoms, and alanine."""
from _q2_12 import ALL, BAD, FULL, STRUT, count, figure, frame, lines, math, middle, np, num, page, structure


@figure("q2-12-your-molecule-outside", size=(FULL, 3.0), kind="graph",
        alt="Points on a grid: heavy atoms from 0 to 14 across, atoms of O and N from 0 to 3 up. The list fills parts of the rows 0, 1 and 2, and a larger point stands for more molecules. Alanine stands at 6 and 3, above all of them.")
def chart(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 15), (-0.5, 3.6), (1.2, 1.4, 13.2, 7.2))
    f.axes("", "", xticks=range(0, 15, 2), yticks=(0, 1, 2, 3), grid=True, over=0)
    where = {}
    for r in ALL:
        p = (count(r["formula"], "C", "O"), count(r["formula"], "O"))
        where[p] = where.get(p, 0) + 1
    assert max(y for _, y in where) == 2 and sum(where.values()) == 74
    for (x, y), n in where.items():
        c.point(f(x, y), color="#6B7280", r=1.8 * math.sqrt(n) + 0.8)
    c.point(f(6, 3), color=BAD, r=3.4)
    c.text(f(6.3, 3.02), STRUT + "alanine", pos="right", gap=0, color=BAD)
    lines(c, 7.2, 0.45, "number of heavy atoms, C, N and O")
    lines(c, 0.3, 7.45, "number of O and N atoms", pos="right", color="muted", size="footnotesize")
    for y, words in ((0.4, "alkanes, alkenes, benzene with a chain"), (1.35, "alcohols, ketones"), (2.35, "esters")):
        c.text(f(14.9, y), STRUT + words, pos="left", gap=0, color="muted", size="footnotesize")
