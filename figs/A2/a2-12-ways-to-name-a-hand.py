"""A2, Chapter 12, fig:hnd-ways. Three ways to the letter of a centre."""

from _a2_12 import FULL, GREY, LIGHT, WIDE, bottle, figure, page, tint, words

COLOURS = "real"
ROWS = ((("a known", "substance"), ("a table with an angle and", "a letter, equal conditions"), ("the letter, by", "comparing"), ("was the first", "letter right?")),
        (("the ring of", "a helper"), ("an OH or NH group, and", "both hands of the helper"), ("the letter, from", "a row of signs"), ("does the shape of", "the model hold?")),
        (("X-rays and", "a crystal"), ("a good crystal, better", "with a heavy atom"), ("the letter, without", "a comparison"), ("is the rest of the", "bottle the same?")))


@figure("a2-12-ways-to-name-a-hand", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A table with three rows. A known substance needs a table with an angle and a letter, gives the letter by comparing, and leaves open whether the first letter was right. The ring of "
            "a helper needs an OH or NH group and both hands of the helper, gives the letter from signs, and leaves open whether the model holds. X-rays need a good crystal, better with "
            "a heavy atom, give the letter without a comparison, and leave open whether the rest of the bottle is the same.")
def ways(c):
    page(c, FULL, 2.7)
    top, h, cols = 6.15, 1.98, (1.75, 4.05, 8.05, 10.95)
    for x, t in zip(cols, ("way", "needs", "gives", "leaves open"), strict=True):
        words(c, x, top + 0.32, t, "mutedtext", pos="right")
    c.segment((0, top), (WIDE, top), color="ink", width=0.9)
    for k, row in enumerate(ROWS):
        y = top - h * (k + 0.5)
        if k % 2 == 0:
            c.path([(0, y - h / 2), (WIDE, y - h / 2), (WIDE, y + h / 2), (0, y + h / 2)], closed=True, fill=tint(GREY, 0.93), color=None, layer=0)
        for x, two in zip(cols, row, strict=True):
            for j, t in enumerate(two):
                words(c, x, y + 0.21 - 0.42 * j, t, pos="right")
        if k == 0:
            bottle(c, 0.85, y - 0.68, "", 0.55)
            words(c, 0.85, y - 0.255, r"\emph{R}", size="footnotesize")
        elif k == 1:
            pts = [(0.85 + 0.5 * a, y + 0.5 * b) for a, b in ((0, 1), (0.866, 0.5), (0.866, -0.5), (0, -1), (-0.866, -0.5), (-0.866, 0.5))]
            c.path(pts, closed=True, color="ink", fill="white", width=1.3)
            c.circle((0.85, y), 0.28, color="ink", width=1.1)
        else:
            c.path([(0.35, y - 0.1), (0.85, y + 0.6), (1.35, y - 0.1), (0.85, y - 0.6)], closed=True, color="ink", fill=tint(LIGHT, 0.8), width=1.1)
            c.path([(0.35, y - 0.1), (0.8, y - 0.02), (1.35, y - 0.1)], color="ink", width=0.8)
            c.path([(0.85, y + 0.6), (0.8, y - 0.02), (0.85, y - 0.6)], color="ink", width=0.8)
        c.segment((0, y - h / 2), (WIDE, y - h / 2), color="light", width=0.6)
