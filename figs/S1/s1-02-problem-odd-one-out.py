"""S1, Chapter 2, fig:mat-problem-odd-one-out. Problem: in each row one thing is made of another material."""

from _s1 import Art, box, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = ((("table", "wood", 0.95), ("door", "wood", 0.86), ("pan", "metal", 0.9), ("chair", "wood", 0.88)),
        (("pillow", "cloth", 0.95), ("sheet", "paper", 0.95), ("shirt", "cloth", 0.95), ("towel", "cloth", 0.9)),
        (("jar", "glass", 1.0), ("glass", "glass", 1.2), ("cup", "glass", 1.05), ("plate", "pottery", 1.1)))


@figure("s1-02-problem-odd-one-out", size=(FULL, 3.6), kind="drawing",
        alt="Three rows with four things in each. First row: a table, a door and a chair with brown lines, and a grey pan that shines. Second row: a pillow, a shirt and a towel with a weave, and a white sheet with ruled lines. "
            "Third row: a jar, a drinking glass and a cup that are clear, and a cream plate with a blue ring.")
def odd_one_out(c):
    page(c, FULL, 3.6)
    for r, row in enumerate(ROWS):
        y = 6.14 - 3.04 * r
        Art(c).shape(box(0.05, y, 13.41, y + 2.94, 0.3), "#FFF6E3", "#C9B99C", 1.0)
        for k, (name, m, s) in enumerate(row):
            thing(Art(c, (1.85 + 3.3 * k - (0.45 if name == "pan" else 0), y + (0.3 if name not in ("pan", "pillow") else 0.8)), s), name, m)
