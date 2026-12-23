"""A1, Chapter 3, fig:std-solids. Eight solids against the six wishes, with a hook, a cross, or a ring for a condition."""

from _a1_03 import RIGHT, STRUT, cross, hook, page, tint

from chb.figlib import FULL, figure

WISHES = ("pure", "formula", "still", "heavy", "soluble", "reaction")
ROWS = (("phthalate", "hhohhh", "ground and dried"), ("benzoic acid", "hhhhoh", "hardly in water, yes in alcohol"), ("sodium carbonate", "hhoohh", "dried; two protons for 106 g/mol"),
        ("borax", "hoohhh", "can lose a part of its ten waters"), ("potassium iodate", "hhhohh", "one unit takes six electrons"),
        ("potassium dichromate", "hhhohh", "poisonous; takes six electrons"), ("sodium chloride", "hhoohh", "dried, and weighed in dry air"),
        ("sodium hydroxide", "xhxxhh", "no: water and carbon dioxide"))
assert all(len(r[1]) == 6 and set(r[1]) & set("ox") for r in ROWS) and len(ROWS) == 8


@figure("a1-03-table-of-solids", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table of eight solids and six wishes. The phthalate has five hooks and a ring at: still in the air. Benzoic acid has a ring at soluble. Sodium carbonate, borax and "
            "sodium chloride have two rings each, potassium iodate and dichromate a ring at heavy. Sodium hydroxide has three crosses.")
def table(c):
    page(c, FULL, 2.6)
    left, step, top, row = 3.95, 0.72, 4.95, 0.6
    for i, w in enumerate(WISHES):
        x = left + step * i
        c.raw(f"\\node[rotate=45,anchor=west,inner sep=1pt] at ({x - 0.05:.3f},{top + 0.35:.3f}) {{\\strut {w}}};")
    c.text((8.35, top + 0.45), STRUT + "the condition", pos="right", color="mutedtext")
    for j, (name, marks, words) in enumerate(ROWS):
        y = top - row * (j + 0.5)
        if j % 2 == 0:
            c.polygon([(0.05, y - row / 2), (13.41, y - row / 2), (13.41, y + row / 2), (0.05, y + row / 2)], fill=tint("#6B7280", 0.92), color=None)
        c.text((0.12, y), STRUT + name, pos="right")
        for i, m in enumerate(marks):
            x = left + step * i
            if m == "h":
                hook(c, x, y, 0.15, colour=RIGHT)
            elif m == "x":
                cross(c, x, y, 0.12)
            else:
                c.circle((x, y), 0.13, n=30, color="#B45309", width=1.6)
        c.text((8.35, y), STRUT + words, pos="right", color="mutedtext")
    c.segment((0.05, top), (13.41, top), color="ink", width=0.8)
