"""F1, Chapter 3, fig:bal-count-rule. Substances = independent reactions + independent sums, for the three examples of the chapter."""

from _f1_03 import BLUE, BOTTLE, FLAME, GREEN, KMSHO, PROPANE, RED, rank, table

from chb.figlib import FULL, figure, tint

ENZYME = [[-1, 1], [-1, 0], [1, -1], [0, 1]]           # E, S, ES, P
assert rank(PROPANE) == 3 and len(FLAME) - 3 == 1
assert rank(ENZYME) == 2 and len(ENZYME) - 2 == 2
VIOLET = table(BOTTLE, KMSHO)
assert rank(VIOLET) == 5 and rank([*VIOLET, [0, 1, 0, 0, 0, 1, 0]]) == 6
ROWS = (
    ("propane flame", ["1"], ["C", "H", "O"], None),
    ("enzyme", ["1", "2"], ["E + ES", "S + ES + P"], None),
    ("violet flask, atoms", ["1", "2"], ["K", "Mn", "S", "H", "O"], None),
    ("violet flask, laboratory", ["1"], ["K", "Mn", "S", "H", "O"], "pairs"),
)


@figure("f1-03-count-rule", size=(FULL, 2.35), kind="drawing",
        alt="Four rows of boxes, one box for each substance. Propane flame: 1 reaction and 3 sums, 4 substances. Enzyme: 2 and 2, 4 substances. Violet flask by its "
            "atoms: 2 and 5, 7 substances. Violet flask with the fact from the laboratory: 1 reaction and 6 sums, 7 substances.")
def count_rule(c):
    dx = 1.75
    for i, (name, reactions, sums, extra) in enumerate(ROWS):
        y = 5.1 - 1.5 * i
        boxes = [(r, BLUE) for r in reactions] + [(s, GREEN) for s in sums] + ([(extra, RED)] if extra else [])
        assert len(boxes) == (4 if i < 2 else 7)
        c.text((5.5, y), name, pos="left", gap=0)
        x = 5.9
        for word, col in boxes:
            wide = 3.5 if "+" in word else dx
            c.polygon([(x, y - 0.5), (x + wide - 0.12, y - 0.5), (x + wide - 0.12, y + 0.5), (x, y + 0.5)], fill=tint(col, 0.7), color=col, width=1.0)
            c.text((x + wide / 2 - 0.06, y), word, pos="center")
            x += wide
        c.label((18.9, y), str(len(boxes)), pos="center")
    c.text((5.9, 6.25), "reactions", pos="right", gap=0, color=BLUE)
    c.text((9.4, 6.25), "sums that stay", pos="right", gap=0, color=GREEN)
    c.text((18.9, 6.25), "substances", pos="center")
    c.view(-0.9, 20.3, -0.1, 6.7)
