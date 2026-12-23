"""E1, Chapter 10, fig:glu-paint-taken-apart. An invented white wall paint in parts of the volume."""

from _e1_10 import CHAIN, GROUND, WATER, WIDTH, box, page, tint, words

from chb.figlib import FULL, figure

PARTS = [("binder", 26, tint(CHAIN, 0.45), "a polymer; it holds the film together"), ("pigment", 6, "white", "titanium dioxide; it makes the paint white"),
         ("filler", 8, GROUND, "chalk; it gives body"), ("water", 59, tint(WATER, 0.72), "it makes the paint a liquid"),
         ("helpers", 1, "#B45309", "against foam, mould and settling")]


@figure("e1-10-paint-taken-apart", size=(FULL, 2.7), kind="drawing",
        alt="A can whose contents are drawn as layers, from the top: binder 26 parts, pigment 6, filler 8, water 59, helpers 1, a thin line at the bottom. A line goes from each "
            "layer to its name, its number and its task. A bracket round the upper three says: 40 parts stay on the wall. A bracket round the lower two says: 60 parts leave it, "
            "or are hardly there.")
def can(c):
    assert sum(p[1] for p in PARTS) == 100 and sum(p[1] for p in PARTS[:3]) == 40
    page(c, FULL, 2.7)
    x0, x1, y0, y1 = 0.35, 2.75, 0.35, 5.75
    c.path([(x0 + 0.1, y1 + 0.1), (x0 + 0.5, y1 + 0.75), (x1 - 0.5, y1 + 0.75), (x1 - 0.1, y1 + 0.1)], color="ink", width=1.2)
    y, places = y1, []
    for name, n, fill, _ in PARTS:
        h = (y1 - y0) * n / 100
        box(c, x0, y - h, x1, y, fill=fill, color="ink", width=0.5)
        places.append(y - h / 2)
        y -= h
    box(c, x0, y0, x1, y1, width=1.4)
    ys = (5.5, 4.55, 3.6, 2.15, 0.75)
    for (name, n, _, task), a, b in zip(PARTS, places, ys, strict=True):
        c.path([(x1, a), (x1 + 0.45, b), (x1 + 0.7, b)], color="muted", width=0.7)
        words(c, x1 + 0.85, b + 0.2, name + f", {n} " + ("part" if n == 1 else "parts"), pos="right", gap=0)
        words(c, x1 + 0.85, b - 0.22, task, pos="right", gap=0, color="mutedtext", size="footnotesize")
    x = WIDTH - 3.2
    for a, b, lines in ((5.85, 3.25, ["40 parts", "stay on", "the wall"]), (2.6, 0.35, ["60 parts leave", "it, or are", "hardly there"])):
        c.path([(x, a), (x + 0.15, a), (x + 0.15, b), (x, b)], color="ink", width=1.0)
        words(c, x + 0.4, (a + b) / 2, lines, pos="right")
