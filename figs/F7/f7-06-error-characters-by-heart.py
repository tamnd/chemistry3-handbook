"""F7, Chapter 6, fig:chr-error-heart. A sheet full of numbers, and four tools with a pencil."""

from _f7 import RIGHT, WRONG, page
from _f7_06 import DARK, ROWS, cross, hook, square, tint

from chb.figlib import FULL, figure

TOOLS = ("ones and signs", "ask $x$, $y$ and $z$", "row times row of signs", "take away what is known")


@figure("f7-06-error-characters-by-heart", size=(FULL, 2.8), kind="drawing",
        alt="Left a sheet that is full of the hundred numbers of the octahedron, with a red cross. Right a list of four tools, ones and signs, ask x, y and z, row times row of signs, take away what is known, with a pencil and a green hook.")
def heart(c):
    page(c, FULL, 2.8)
    square(c, (0.5, 0.9), (6.1, 6.9), color=DARK, fill="white", width=1.2)
    lines = list(ROWS["Oh"].values())
    for i, line in enumerate(lines):
        for j, v in enumerate(line):
            c.label((0.95 + 0.52 * j, 6.5 - 0.57 * i), str(v), pos="center", size="footnotesize", tick=True, color="mutedtext")
    assert sum(map(len, lines)) == 100
    c.text((3.0, 0.42), "a hundred numbers to learn")
    cross(c, (5.75, 0.42), 0.2)
    square(c, (7.3, 2.1), (13.0, 6.9), color=DARK, fill=tint("#FDE68A", 0.4), width=1.2)
    for k, words in enumerate(TOOLS):
        c.label((7.8, 6.2 - 1.12 * k), str(k + 1), pos="center", color=RIGHT)
        c.text((10.4, 6.2 - 1.12 * k), words, size="small")
    c.path([(8.0, 1.6), (11.6, 1.6), (12.3, 1.42), (11.6, 1.24), (8.0, 1.24)], closed=True, color=DARK, fill="#FBBF24", width=1.0)
    c.path([(11.6, 1.6), (12.3, 1.42), (11.6, 1.24)], closed=True, color=DARK, fill="#FDE9C8", width=1.0)
    c.path([(12.1, 1.47), (12.3, 1.42), (12.1, 1.37)], closed=True, color=DARK, fill=DARK, width=1.0)
    c.text((9.9, 0.42), "four tools and a pencil")
    hook(c, (12.3, 0.42), 0.2)
    assert WRONG
