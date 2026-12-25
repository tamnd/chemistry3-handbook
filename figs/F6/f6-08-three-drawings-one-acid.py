"""F6, Chapter 8, fig:smo-one-acid. Acetic acid by type, after Couper with O of weight 16, and with the circles of 1861."""

from _f6_08 import FULL, GREY, INK, SOURCE, atom, canvas, card, ch, dots, figure, say, strokes, tower

HEADS = ("by type", "after Couper, O = 16", "after Loschmidt")


@figure("f6-08-three-drawings-one-acid", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Acetic acid three times. By type: C2H3O and H before a bracket and O. After Couper: two C one below the other, with dotted lines to O H, to O and to three H. "
            "After Loschmidt: two large circles for carbon that touch, three small ones for hydrogen, a double circle for oxygen that overlaps with a carbon and has two strokes, and a second double circle with a small one.")
def three(c):
    canvas(c, FULL, 1.75)
    for k, words in enumerate(HEADS):
        x0 = (0.05, 3.65, 7.95)[k]
        x1 = (3.45, 7.75, 13.4)[k]
        card(c, x0, 0.05, x1, 3.75, GREY, 1.0)
        say(c, (x0 + x1) / 2, 4.1, words, color=SOURCE)
    tower(c, 2.0, 1.9, ch("C2H3O"), "H", size="normalsize", d=0.36)
    x, y = 4.95, 1.95
    for v in (0.7, -0.9):
        c.text((x, y + v), "C", color=INK, size="normalsize")
    dots(c, (x, y + 0.5), (x, y - 0.72), n=5)
    dots(c, (x + 0.12, y + 0.8), (x + 0.85, y + 1.0))
    dots(c, (x + 0.12, y + 0.58), (x + 0.85, y + 0.3))
    dots(c, (x + 0.12, y - 0.9), (x + 0.85, y - 0.9))
    for v, words in ((1.05, "OH"), (0.25, "O"), (-0.9, "H$^3$")):
        c.text((x + 0.95, y + v), words, pos="right", gap=0, color=INK, size="normalsize")
    x, y = 9.35, 2.2
    atom(c, x, y, "C")
    for u, v in ((-0.75, 0), (0, 0.75), (0, -0.75)):
        atom(c, x + u, y + v, "H")
    atom(c, x + 1.1, y, "C")
    atom(c, x + 1.1, y - 0.8, "O")
    strokes(c, x + 1.1, y - 0.465, 2, across=False)
    atom(c, x + 2.07, y, "O")
    atom(c, x + 2.69, y, "H")
