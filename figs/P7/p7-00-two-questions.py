"""P7, How to use this book, fig:p7-two-questions. A cell part by part, the two questions, and the chapters that answer them."""

from _p7_00 import OXIDIZED, REDUCED, STRUT, W, page, tint

from chb.figlib import FULL, figure

ROWS = [("a border at rest", "a step, set by the amounts", (2, 5, 14), "a layer fills up", (4,)),
        ("a border with a current", "a push over the hill", (7,), "the crossing", (7, 12)),
        ("the liquid", "current times resistance", (1,), "the walk of the ions", (1, 3)),
        ("a wall", "a voltage between two waters", (8,), "the ion that hardly passes", (8,)),
        ("the way to the metal", "a lack at the metal", (9,), "the new partners", (9, 10)),
        ("the whole cell", "a sum, and some heat", (6, 13), "a small wave tells", (11, 13))]
assert {n for _, _, a, _, b in ROWS for n in a + b} == set(range(1, 15))
H = 0.72


@figure("p7-00-two-questions", size=(FULL, 2.05), aspect="auto", kind="map",
        alt="A table with six parts of a cell. Under the question where are the volts: a border at rest has a step that the amounts set, Chapters 2, 5 and 14; a border with a current has a push over the hill, 7; the liquid has current times resistance, 1; "
            "a wall has a voltage between two waters, 8; the way to the metal has a lack at the metal, 9; the whole cell has a sum and some heat, 6 and 13. Under the question which part is slow: a layer fills up, 4; the crossing, 7 and 12; the walk of the "
            "ions, 1 and 3; the ion that hardly passes, 8; the new partners, 9 and 10; a small wave tells, 11 and 13.")
def two(c):
    page(c, FULL, 2.05)
    for x, words, ink in ((3.75, "Where are the volts?", OXIDIZED), (8.75, "Which part is slow?", REDUCED)):
        c.text((x, 4.8), STRUT + words, pos="right", color=ink, gap=0)
    for k, (part, volts, a, slow, b) in enumerate(ROWS):
        y = 4.1 - H * k
        if k % 2 == 0:
            c.polygon([(0.05, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.05, y + H / 2)], fill=tint("accent", 0.93), color=None)
        c.text((0.2, y), STRUT + part, pos="right", size="small", gap=0)
        for x, words, chapters, ink in ((3.75, volts, a, OXIDIZED), (8.75, slow, b, REDUCED)):
            c.text((x, y + 0.14), STRUT + words, pos="right", size="small", gap=0)
            c.text((x, y - 0.19), STRUT + ("Chapter " if len(chapters) == 1 else "Chapters ") + ", ".join(map(str, chapters)), pos="right", size="tiny", color=ink, gap=0)
