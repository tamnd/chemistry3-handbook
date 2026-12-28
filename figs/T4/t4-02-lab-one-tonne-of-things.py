"""T4, Chapter 2, fig:fed-lab-one-tonne-of-things. Six drawn labels to try the search with."""

from _t4_02 import FILL, FULL, box, figure, page, words


@figure("t4-02-lab-one-tonne-of-things", size=(FULL, 2.7), kind="drawing",
        alt="Six drawn label cards. A bottle with the letters PET. A bag with PE. A T-shirt with 100 percent cotton. A sponge with polyurethane. A bag of flour with wheat flour. Baking soda with E 500.")
def views(c):
    page(c, FULL, 2.7)
    for i, (n, thing, label) in enumerate(((1, "drink bottle", "PET"), (2, "freezer bag", "PE"), (3, "T-shirt", "100 \\% cotton"), (4, "sponge", "polyurethane"), (5, "bag of flour", "wheat flour"), (6, "baking soda", "E 500"))):
        x, y = 0.2 + 4.5 * (i % 3), 3.5 - 3.25 * (i // 3)
        box(c, x, y, x + 4.2, y + 2.95)
        words(c, x + 0.3, y + 2.45, f"{n}  {thing}", pos="right")
        c.rounded_rect(x + 0.5, y + 0.45, x + 3.7, y + 1.75, 0.1, color="ink", width=1.0, fill="#FFFFFF", layer=FILL)
        words(c, x + 2.1, y + 1.1, label)
