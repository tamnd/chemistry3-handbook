"""P8, Chapter 9: three questions to a clear glass, and two answers to each."""

from _p8_09 import FULL, GREY, HEAD, OIL, WATER, figure, page, rect, tint, words

ROWS = ((("Look.", "Is it clear?"), ("sometimes", "a fine one is clear"), ("yes", "it is always clear")),
        (("Wait.", "Is it the same after a year?"), ("no", "but it can take long"), ("yes", "nothing changes")),
        (("Make it again in another way.", "The same drops?"), ("no", "they remember the mixer"), ("yes", "the way does not matter")))


@figure("p8-09-three-tests", size=(FULL, 2.75), kind="drawing",
        alt="A table with three questions and two liquids. Is it clear? An emulsion sometimes, a microemulsion always. Is it the same after a year? An emulsion "
            "no, but it can take long; a microemulsion yes. Made in another way, are the drops the same? An emulsion no, a "
            "microemulsion yes.")
def tests(c):
    page(c, FULL, 2.75)
    xs, top = (0.15, 5.2, 9.3, 13.3), 6.8
    for k, t in ((1, "emulsion, fine or not"), (2, "microemulsion")):
        rect(c, xs[k], 5.7, xs[k + 1], top, GREY, 0.9, tint(WATER, 0.85) if k == 2 else tint(OIL, 0.8))
        words(c, (xs[k] + xs[k + 1]) / 2, 6.25, t)
    words(c, 0.3, 6.25, "a clear glass with oil in it", pos="right", colour="mutedtext")
    for j, row in enumerate(ROWS):
        y1 = 5.7 - 1.83 * j
        for k in range(3):
            rect(c, xs[k], y1 - 1.83, xs[k + 1], y1, GREY, 0.9, tint(GREY, 0.95))
            a, b = row[k]
            if k == 0:
                words(c, xs[0] + 0.2, y1 - 0.68, f"{j + 1}. {a}", pos="right")
                words(c, xs[0] + 0.55, y1 - 1.15, b, pos="right")
            else:
                words(c, (xs[k] + xs[k + 1]) / 2, y1 - 0.68, a, colour=HEAD if a != "yes" else "#0B6B4F")
                words(c, (xs[k] + xs[k + 1]) / 2, y1 - 1.15, b, colour="mutedtext")
