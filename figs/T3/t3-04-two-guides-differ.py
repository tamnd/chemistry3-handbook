"""T3, Chapter 4, fig:svt-two-guides. Four liquids in two guides, with the lowest of the four marks dark."""

from _t3 import MASS, STRUT, page, tint, words
from _t3_04 import FIELDS, LIQUIDS, score

from chb.figlib import figure


@figure("t3-04-two-guides-differ", size=(5.3, 3.3), kind="graph", aspect="auto",
     alt="Four liquids. Left the field of the list of 2014, right four bars for waste, health, fire, and water and air, and the one mark. Sulfolane: recommended; 5.2, 3.2, 10.0, 6.0; 5.6. Ethanol: recommended; 4.2, 8.9, 7.7, 6.7; 6.6. Acetone: recommended or problematic; 3.3, 7.7, 6.0, 7.7; 5.9. Toluene: problematic; 7.4, 6.5, 7.1, 3.7; 6.0. The lowest mark of each is dark.")
def two(c):
    page(c, 5.3, 3.3)
    sulfolane = (5.2, 3.2, 10.0, 6.0)
    rows = (("sulfolane", 1, sulfolane), ("ethanol", LIQUIDS["ethanol"].field, LIQUIDS["ethanol"].marks), ("acetone", LIQUIDS["acetone"].field, LIQUIDS["acetone"].marks), ("toluene", LIQUIDS["toluene"].field, LIQUIDS["toluene"].marks))
    words(c, 3.6, 7.95, "list of 2014", colour="mutedtext")
    words(c, 9.4, 7.95, "table of 2021, 1 is bad and 10 is good", colour="mutedtext")
    X = [5.2, 6.95, 8.7, 10.45]
    for x, n in zip(X, ("waste", "health", "fire", "water, air")):
        words(c, x, 7.4, n, pos="right", size="small")
    words(c, 13.1, 7.4, "mark", pos="left", size="small")
    for k, (name, field, marks) in enumerate(rows):
        y = 6.2 - 1.55 * k
        if k:
            c.segment((0.3, y + 0.98), (13.1, y + 0.98), color="light", width=0.7)
        words(c, 0.3, y + 0.2, name, pos="right")
        words(c, 3.6, y + 0.2, FIELDS[field].replace(" or ", " or|").split("|"), size="small")
        for x, m in zip(X, marks):
            low = m == min(marks)
            c.polygon([(x, y), (x + 1.4, y), (x + 1.4, y + 0.4), (x, y + 0.4)], color="light", width=0.6)
            c.polygon([(x, y), (x + 0.14 * m, y), (x + 0.14 * m, y + 0.4), (x, y + 0.4)], fill="ink" if low else tint(MASS, 0.65), color=None)
            c.text((x, y + 0.6), STRUT + f"{m:.1f}", pos="right", size="small", gap=0, color="ink" if low else "mutedtext")
        words(c, 13.1, y + 0.2, f"{score(marks):.1f}", pos="left")
