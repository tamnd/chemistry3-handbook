"""P5, Chapter 6, fig:nmd-check-count. Five molecules and five counts for the check question. One count is wrong."""

from _p5 import page, tint

from chb.figlib import figure

ROWS = [("water", r"H$_2$O", 3, "bent", 3), ("carbon dioxide", r"CO$_2$", 3, "straight", 4), ("ammonia", r"NH$_3$", 4, "a flat umbrella", 6),
        ("ethene", r"C$_2$H$_4$", 6, "flat", 10), ("methane", r"CH$_4$", 5, "a pyramid", 9)]
assert [3 * n - (5 if form == "straight" else 6) - said for _, _, n, form, said in ROWS] == [0, 0, 0, 2, 0]


@figure("p5-06-check-count", size=(5.3, 1.75), kind="drawing",
        alt="A table with five molecules. Water, 3 atoms, bent, 3 dances. Carbon dioxide, 3 atoms, straight, 4 dances. Ammonia, 4 atoms, 6 dances. Ethene, 6 atoms, flat, 10 dances. Methane, 5 atoms, 9 dances.")
def count(c):
    page(c, 5.3, 1.75)
    xs = (0.7, 4.0, 6.4, 8.1, 12.2)
    for x, words in zip(xs, ("molecule", "formula", "atoms", "form", "dances?"), strict=True):
        c.text((x, 4.05), r"\strut " + words, pos="right" if x not in (6.4, 12.2) else "center", size="small", color="mutedtext", gap=0)
    c.segment((0.5, 3.72), (12.95, 3.72), width=0.8)
    for k, (name, formula, atoms, form, said) in enumerate(ROWS):
        y = 3.35 - 0.68 * k
        if k % 2 == 0:
            c.polygon([(0.5, y - 0.33), (12.95, y - 0.33), (12.95, y + 0.33), (0.5, y + 0.33)], fill=tint("accent", 0.93), color=None)
        for x, words in zip(xs, (name, formula, str(atoms), form, str(said)), strict=True):
            c.text((x, y), r"\strut " + words, pos="right" if x not in (6.4, 12.2) else "center", gap=0)
