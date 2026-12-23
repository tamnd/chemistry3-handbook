"""A1, Chapter 9, fig:grv-cures. Three places of a guest against three cures."""

from _a1_09 import RIGHT, STRUT, W, ball, cross, hook, page, salt

from chb.figlib import FULL, figure

H = 2.75
TABLE = (("on the surface", ("yes", "a little", "yes")), ("in a hole", ("no", "yes", "yes")), ("in the crystal", ("no", "no", "yes")))


@figure("a1-09-cure-for-each", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table. A guest on the surface: washing helps, waiting helps a little, dissolving and doing it again helps. A guest in a hole: washing does not help, waiting helps, doing it again helps. A guest in "
            "the crystal: only doing it again helps.")
def table(c):
    page(c, FULL, H)
    xs, a = (5.75, 8.55, 11.65), 0.2
    for x, t in zip(xs, ("wash", "wait", "do it again"), strict=True):
        c.text((x, 6.45), STRUT + f"\\textbf{{{t}}}")
    for x, t in zip(xs, ("with a little liquid", "in the warm solution", "dissolve, precipitate"), strict=True):
        c.text((x, 5.98), STRUT + t, color="mutedtext")
    for i, (name, cells) in enumerate(TABLE):
        y = 4.6 - 1.85 * i
        c.segment((0.1, y + 0.95), (W - 0.1, y + 0.95), color="light", width=0.9)
        x0, y0 = 0.55, y - 2 * a
        hole = {(2, 1), (3, 1), (2, 2), (3, 2), (2, 3), (3, 3)}
        salt(c, x0, y0, 6, 5, a, holes=hole if i == 1 else (), guests={(2, 2)} if i == 2 else ())
        if i == 0:
            for u, v in ((1, 5.2), (4, 5.2), (6.2, 1), (6.2, 3), (3, -1.2)):
                ball(c, x0 + u * a, y0 + v * a, "guest", a)
        if i == 1:
            for u, v in ((2.3, 1.4), (2.7, 2.6)):
                ball(c, x0 + u * a, y0 + v * a, "guest", 0.95 * a)
        c.text((2.15, y), STRUT + name, pos="right")
        for x, t in zip(xs, cells, strict=True):
            if t == "yes":
                hook(c, x, y, 0.26)
            elif t == "no":
                cross(c, x, y, 0.2)
            else:
                c.text((x, y), STRUT + t, color=RIGHT)
