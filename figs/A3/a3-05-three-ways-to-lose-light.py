"""A3, Chapter 5, fig:glw-three-ways. Three ways in which a glow lies, and what a dilution to the half shows."""

from _a3_05 import DISTURB, FULL, page, rect, words

from chb.figlib import figure


@figure("a3-05-three-ways-to-lose-light", size=(FULL, 3.5), kind="drawing",
        alt="A table with three columns. Too much of something that absorbs: the glow falls by less than half, or it rises; the absorbance is "
            "large; dilute more. A partner puts it out: the glow falls by less than half and never rises; the absorbance can "
            "be small; add a known amount. Light from elsewhere: a part of the glow stays; the blank glows too; take the "
            "blank away or change the pair of wavelengths.")
def fig(c):
    page(c, FULL, 3.5)
    heads = (("too much that", "absorbs"), ("a partner", "puts it out"), ("light from", "elsewhere"))
    inks = ("ink", DISTURB, "#86198F")
    cells = (
        (("falls by less", "than half, or", "it rises"), ("falls by less", "than half,", "never rises"), ("a part of it", "stays")),
        (("absorbance", "is large"), ("absorbance", "can be small"), ("the blank", "glows too")),
        (("dilute until", "halving halves"), ("add a known", "amount"), ("subtract blank,", "or other pair")),
    )
    names = (("half as", "strong: the", "glow"), ("a second", "sign"), ("the way", "out"))
    ys = (7.0, 4.65, 2.65, 0.65)
    for i, (rows, ink) in enumerate(zip(heads, inks, strict=True)):
        x0 = 2.75 + 3.55 * i
        rect(c, x0, ys[0] + 0.1, x0 + 3.35, 8.4, color=ink, fill=ink, k=0.85)
        words(c, x0 + 1.68, 7.98, *rows, color=ink)
        for j in range(3):
            rect(c, x0, ys[j + 1] + 0.1, x0 + 3.35, ys[j], color=ink, width=0.7)
            t = cells[j][i]
            words(c, x0 + 1.68, (ys[j] + ys[j + 1] + 0.1) / 2 + 0.21 * (len(t) - 1), *t)
    for j, t in enumerate(names):
        words(c, 0.2, (ys[j] + ys[j + 1] + 0.1) / 2 + 0.21 * (len(t) - 1), *t, pos="right", color="mutedtext")
