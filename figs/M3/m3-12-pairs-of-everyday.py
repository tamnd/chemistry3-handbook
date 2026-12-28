"""M3, Chapter 12, section 1. Four pairs and what each partner does."""

# names
import math

from _m3 import CERAMIC, METAL, page, rect, says, words
from _m3_12 import PROTEIN, WOOD, thread

from chb.figlib import FILL, FULL, MAIN, figure, tint
# end

H = 3.5
ROWS = (("plywood", ["threads of wood", "along the board"], ["the sheet that", "lies across"], ["it would split", "along the grain"]),
        ("concrete with steel", ["steel, where", "it is pulled"], ["concrete, where", "it is pressed"], ["the thin bars", "would fold"]),
        ("tyre", "cords", ["rubber, and it", "keeps the air in"], ["a net of cords", "holds no air"]),
        ("bone", "plates of mineral", ["protein between", "the plates"], ["it would break", "like a tile"]))


@figure("m3-12-pairs-of-everyday", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with four rows and small pictures. Plywood: threads of wood along the board carry, the sheet across holds, and without it the board would split. Concrete with steel: steel carries the pull, concrete the push. Tyre: cords carry, rubber holds the air. Bone: plates of mineral carry, protein holds, and without the protein it would break like a tile.")
def pairs(c):
    page(c, FULL, H)
    xs = (0.3, 3.3, 6.75, 10.0)
    for x, t in zip(xs[1:], ("one carries", "the other one holds", "without the second"), strict=True):
        words(c, x, 8.35, rf"\textbf{{{t}}}", pos="right", gap=0)
    for r, row in enumerate(ROWS):
        y = 7.05 - 1.85 * r
        c.segment((0.3, y + 0.93), (13.35, y + 0.93), color="light", width=0.8)
        words(c, 0.3, y - 0.6, rf"\textbf{{{row[0]}}}", pos="right", gap=0)
        for x, t in zip(xs[1:], row[1:], strict=True):
            words(c, x, y + 0.15, t, pos="right", gap=0, colour="mutedtext" if x == xs[3] else "ink")
        x0, x1, y0, y1 = 0.35, 2.45, y - 0.25, y + 0.65
        if r == 0:
            for k in range(5):
                a = y0 + 0.18 * k
                rect(c, x0, a, x1, a + 0.18, colour=WOOD, width=0.8, fill=tint(WOOD, 0.75 if k % 2 == 0 else 0.45), layer=FILL)
                for j in range(3 if k % 2 == 0 else 14):
                    if k % 2 == 0:
                        c.segment((x0 + 0.1 + 0.5 * j, a + 0.09), (x0 + 0.5 + 0.5 * j, a + 0.09), color=WOOD, width=0.5)
                    else:
                        c.circle((x0 + 0.09 + 0.124 * j, a + 0.09), 0.025, fill=WOOD, color=WOOD, width=0.2)
        elif r == 1:
            rect(c, x0, y0, x1, y1, colour=CERAMIC, width=1.0, fill=tint(CERAMIC, 0.84), layer=FILL)
            for u, v in ((0.2, 0.7), (0.5, 0.45), (0.85, 0.72), (1.2, 0.5), (1.5, 0.74), (0.35, 0.3), (1.0, 0.36), (1.62, 0.36)):
                c.circle((x0 + u, y0 + v), 0.07, fill=tint(CERAMIC, 0.6), color=CERAMIC, width=0.4)
            thread(c, x0, y0 + 0.14, x1, y0 + 0.14, wide=0.1, colour=METAL)
        elif r == 2:
            for k, (u, colour) in enumerate(((0.52, "#374151"), (0.34, "#ffffff"))):
                c.circle((1.25, y + 0.2), u, fill=tint("#374151", 0.35) if k == 0 else "#ffffff", color=colour if k == 0 else "#374151", width=1.0, layer=FILL)
            for k in range(20):
                a = math.pi * k / 10
                c.segment((1.25 + 0.37 * math.cos(a), y + 0.2 + 0.37 * math.sin(a)), (1.25 + 0.49 * math.cos(a + 0.25), y + 0.2 + 0.49 * math.sin(a + 0.25)), color="#ffffff", width=0.8)
        else:
            rect(c, x0, y0, x1, y1, colour=PROTEIN, width=1.0, fill=tint(PROTEIN, 0.8), layer=FILL)
            for k in range(4):
                for j in range(-1, 4):
                    a, b = max(x0, x0 + 0.56 * j + (0.28 if k % 2 else 0) + 0.04), min(x1, x0 + 0.56 * j + (0.28 if k % 2 else 0) + 0.52)
                    if b - a > 0.05:
                        rect(c, a, y0 + 0.08 + 0.21 * k, b, y0 + 0.19 + 0.21 * k, colour=CERAMIC, width=0.6, fill=tint(CERAMIC, 0.5), layer=MAIN)
    says(c, 13.35, 0.2, "drawn, not to scale")
