"""E1, Chapter 10, fig:glu-codes-in-the-triangle. The seven codes, what their chains do, and things at home."""

from _e1_10 import page, polar, words

from chb.figlib import FULL, figure

ROWS = ((1, "PET", "tangle, some crystals", "clear drink bottles, fibres"),
        (2, "HDPE", "crystals", "milk bottles, caps"),
        (3, "PVC", "tangle", "window frames, pipes, flooring"),
        (4, "LDPE", "crystals", "bags, soft bottles"),
        (5, "PP", "crystals", "cups for take-away food, flower pots"),
        (6, "PS", "tangle", "stiff clear cups, white foam boxes"),
        (7, "others", "of every kind", "PLA cups, PC, mixtures"))


def triangle(c, p, n, r=0.47):
    pts = [polar(p, 90 + 120 * k, r) for k in range(3)]
    for k in range(3):
        a, b = pts[k], pts[(k + 1) % 3]
        t = [(a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])) for f in (0.16, 0.9)]
        c.arrow(t[1], t[0], color="ink", width=1.0)
    words(c, p[0], p[1], str(n), size="footnotesize")


@figure("e1-10-codes-in-the-triangle", size=(FULL, 3.1), kind="drawing",
        alt="A table with seven rows, each with a triangle of three arrows and a number. 1 PET, tangle and some crystals, clear drink bottles and fibres. 2 HDPE, crystals, milk bottles and caps. 3 PVC, "
            "tangle, window frames, pipes, flooring. 4 LDPE, crystals, bags and soft bottles. 5 PP, crystals, cups for take-away food, flower pots. 6 PS, tangle, stiff clear cups and white foam boxes. 7 others, of every kind, PLA cups, PC, mixtures.")
def codes(c):
    page(c, FULL, 3.1)
    top, h = 7.0, 0.93
    for x, t in ((0.1, "code"), (1.3, "name"), (3.3, "its chains"), (7.3, "often at home")):
        words(c, x, 7.4, t, pos="right", gap=0)
    c.segment((0.05, top + 0.05), (13.5, top + 0.05), color="ink", width=1.0)
    for k, (n, name, chains, things) in enumerate(ROWS):
        y = top - h * (k + 0.5)
        triangle(c, (0.55, y - 0.1), n)
        for x, t in ((1.3, name), (3.3, chains), (7.3, things)):
            words(c, x, y, t, pos="right", gap=0)
        c.segment((0.05, y - h / 2), (13.5, y - h / 2), color="muted", width=0.5)
