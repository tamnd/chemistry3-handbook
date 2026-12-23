"""A1, Chapter 9, fig:grv-part-two-map. Chapters 4 to 9 around one flask, with a question on each arrow."""

from _a1_09 import ANALYTE, PRODUCT, STRUT, W, WALL, WATER, box, go, lines, page, tint

from chb.figlib import FULL, figure

H = 3.5
LEFT = ((4, "which form is it in?", "speciation"), (5, "how much acid or base?", "titration with a base"), (6, "what does the ion feel?", "activity"))
RIGHT = ((7, "how much of a metal ion?", "a ring around the ion"), (8, "how many electrons?", "redox titration"), (9, "what does it weigh?", "a pure solid"))


@figure("a1-09-part-two-map", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A flask in the middle with six arrows to six boxes. Chapter 4, speciation: which form is it in? Chapter 5, titration with a base: how much acid or base? Chapter 6, activity: what does the ion feel? Chapter 7, a ring around the "
            "ion: how much of a metal ion? Chapter 8, redox titration: how many electrons? Chapter 9, a pure solid: what does it weigh?")
def around(c):
    page(c, FULL, H)
    x, y, w = W / 2, 3.0, 4.1
    c.polygon([(x - 0.88, y + 0.55), (x + 0.88, y + 0.55), (x + 1.2, y), (x - 1.2, y)], fill=WATER, color=None)
    c.segment((x - 0.88, y + 0.55), (x + 0.88, y + 0.55), color=ANALYTE, width=0.8)
    c.path([(x - 0.3, y + 2.6), (x - 0.3, y + 1.6), (x - 1.2, y), (x + 1.2, y), (x + 0.3, y + 1.6), (x + 0.3, y + 2.6)], color=WALL, width=1.6)
    c.text((x, y - 0.45), STRUT + "a sample in water", color="mutedtext")
    for side, rows in ((-1, LEFT), (1, RIGHT)):
        for k, (n, question, name) in enumerate(rows):
            v = 7.4 - 3.0 * k
            a = 0.1 if side < 0 else W - 0.1 - w
            colour = PRODUCT if n == 9 else ANALYTE
            box(c, a, v - 0.55, a + w, v + 0.55, fill=tint(colour, 0.88), color=colour, width=1.3)
            lines(c, a + w / 2, v, (f"\\textbf{{Chapter {n}}}", name))
            c.text((a + w / 2, v - 0.88), f"{STRUT}\\emph{{{question}}}", color="mutedtext")
            go(c, (x + side * 1.15, y + 1.3 + 0.75 * (1 - k)), (x + side * 2.35, v))
