"""F2, Chapter 13, fig:was-matrix. Seven lines of a store against each other: together, apart, or ask."""

from _f2_13_store import ACID, GOOD, OXIDIZER, SOLID, SOLVENT, tint, words

from chb.figlib import FULL, figure

LINES = [("liquids that burn", SOLVENT), ("acetic acid", ACID), ("other acids", ACID), ("nitric acid", ACID), ("bases", GOOD), ("oxidizers", OXIDIZER), ("salts, solids", SOLID)]
ASK = {(1, 0), (2, 1), (5, 5)}


@figure("f2-13-matrix-of-neighbours", size=(0.9 * FULL, 2.4), kind="graph",
        alt="A table with a staircase shape. Its lines are liquids that burn, acetic acid, other acids, nitric acid, bases, oxidizers, and salts and solids. Each line may stand together with its own kind, "
            "but for oxidizers the answer is ask. Acetic acid with liquids that burn, and acetic acid with other acids: ask. All other pairs: apart.")
def matrix(c):
    c.view(0, 12.06, 0.8, 6.03)
    x0, w, h = 2.75, 1.3, 0.72
    for i, (name, colour) in enumerate(LINES):
        y = 5.55 - h * i
        words(c, x0 - 0.15, y, name, pos="left", color=colour)
        for j in range(i + 1):
            x = x0 + w * (j + 0.5)
            kind = "ask" if (i, j) in ASK else "together" if i == j else "apart"
            fill, tone = {"ask": ("#F6E7C1", "ink"), "together": (tint(GOOD, 0.78), "ink"), "apart": (tint("#B3471B", 0.72), "ink")}[kind]
            c.polygon([(x - w / 2 + 0.03, y - h / 2 + 0.03), (x + w / 2 - 0.03, y - h / 2 + 0.03), (x + w / 2 - 0.03, y + h / 2 - 0.03), (x - w / 2 + 0.03, y + h / 2 - 0.03)], fill=fill, color=None)
            words(c, x, y, kind, size="scriptsize", color=tone)
        if i < 6:
            words(c, x0 + w * (i + 1) + 0.12, y, name, pos="right", size="scriptsize", color=colour)
