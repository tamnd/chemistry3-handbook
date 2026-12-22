"""F2, Chapter 5, fig:mak-change. A table: what time does to five solutions."""

from _f2_05 import GOOD, PUSH, STEEL, tint

from chb.figlib import FULL, figure

HEAD = ("solution", "what happens", "so it is kept")
ROWS = [("sodium chloride", "only water can leave", "in any clean, closed bottle"), ("sodium hydroxide", "takes carbon dioxide from the air", "closed tightly, in plastic"),
        ("silver nitrate", "turns grey in light", "in brown glass"), ("hydrogen peroxide", "falls apart into water and oxygen", "in the dark, for a short time"),
        ("vitamin C", "the oxygen of the air uses it up", "not at all: make it fresh")]
X = (0.15, 3.75, 9.2)


@figure("f2-05-solutions-that-change", size=(FULL, 2.6), kind="graph",
        alt="A table with five solutions. Sodium chloride: only water can leave; any clean, closed bottle. Sodium hydroxide: takes carbon dioxide from the air; closed tightly, in plastic. "
            "Silver nitrate: turns grey in light; brown glass. Hydrogen peroxide: falls apart into water and oxygen; in the dark, for a short time. Vitamin C: the oxygen of the air "
            "uses it up; make it fresh.")
def change(c):
    c.view(0, 14.4, 0, 6.3)
    c.path([(0, 5.3), (14.4, 5.3), (14.4, 6.25), (0, 6.25)], closed=True, fill=tint(STEEL, 0.78), color=None)
    for x, words in zip(X, HEAD, strict=True):
        c.text((x, 5.78), words, pos="right", gap=0)
    for i, row in enumerate(ROWS):
        y = 4.75 - 1.02 * i
        c.segment((0, y - 0.5), (14.4, y - 0.5), color="light", width=0.6)
        c.circle((3.4, y), 0.13, fill=GOOD if i == 0 else PUSH, color=None)
        for x, words in zip(X, row, strict=True):
            c.text((x, y), words, pos="right", gap=0)
