"""O3, Chapter 1: ladder of evidence."""

from _o3_01 import LEFT_OVER, lines, page, tint, words

from chb.figlib import FULL, figure


@figure("o3-01-ladder-of-evidence", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A stair with seven steps that goes up from left to right, each with a witness and the chapters of this volume. Order "
            "of reaction, Chapters 1 and 5. Marked atom, Chapter 1. Crossover test, Chapter 1. Entropy and volume, Chapter 6. Row "
            "of groups, Chapter 7. Isotope effect, Chapter 8. Ratio of products, Chapter 9.")
def ladder_of_evidence(c):
    page(c, FULL, 2.95)
    steps = ((["order of", "reaction"], "1, 5"), (["marked", "atom"], "1"), (["crossover", "test"], "1"), (["entropy,", "volume"], "6"), (["row of", "groups"], "7"), (["isotope", "effect"], "8"), (["ratio of", "products"], "9"))
    w = 1.88
    for k, (t, n) in enumerate(steps):
        x, up = 0.15 + w * k, 0.95 + 0.82 * k
        c.polygon([(x, 0.15), (x + w, 0.15), (x + w, up), (x, up)], fill=tint(LEFT_OVER, 0.9 - 0.06 * k), color=LEFT_OVER, width=0.9)
        lines(c, x + w / 2, up + 0.55, t)
        words(c, x + w / 2, 0.5, "Ch. " + n)
    words(c, 0.2, 6.9, "a finer question", "mutedtext", pos="right")
    c.arrow((3.2, 6.9), (4.6, 6.9), color="mutedtext", width=0.9)
