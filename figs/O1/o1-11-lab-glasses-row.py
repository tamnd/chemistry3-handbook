"""O1, Chapter 11, fig:cjg-lab-glasses. The four glasses of the home lab. The colours are what the chapter foretells, not a result."""

from _o1_11 import OIL, OILY, WATER, glass, page, words

from chb.figlib import FULL, figure

H = 2.4


@figure("o1-11-lab-glasses-row", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Four numbered glasses. 1: water with grated carrot. 2: oil with grated carrot. 3: oil with a second portion of carrot after the first was taken "
            "out. 4: oil alone. The drawing shows the colours that the chapter foretells.")
def row(c):
    page(c, FULL, H)
    deep = "#EC8A1E"
    for k, (fill, shreds, a, b) in enumerate(((WATER, 16, "water", "and carrot"), (OILY, 16, "oil", "and carrot"),
                                              (deep, 16, "oil and carrot,", "a second portion"), (OIL, 0, "oil alone", "to compare"))):
        x = 1.95 + 3.2 * k
        words(c, x, 5.75, str(k + 1), "accent")
        glass(c, x, 1.55, 1.9, 3.7, fill, level=0.6, shreds=shreds, seed=k + 2)
        words(c, x, 1.0, a)
        words(c, x, 0.55, b)
