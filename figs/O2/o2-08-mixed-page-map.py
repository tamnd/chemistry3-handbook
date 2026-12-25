"""O2, Chapter 8, fig:mic-mixed-map. The ten rows of the mixed page, their words and their chapters."""

from _o2_08 import FULL, figure, page, panel, say, word

H = 3.3
ROWS = [("a", "alcohol and anhydride", "A L", 5), ("b", "acetone in heavy water", "H", 6), ("c", "glucose closes a ring", "A", 2), ("d", "retinal and a lysine", "A L", 3),
        ("e", "propanal with itself", "H E H L*", 7), ("f", "two rings from two pieces", "H E H E H L*", 8), ("g", "an acetal in water", "L A L", 2), ("h", "an ester with itself", "H E L H", 7),
        ("i", "a thiol goes again", "H L*", 8), ("j", "nylon in strong acid", "A L", 5)]


@figure("o2-08-mixed-page-map", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table of ten rows. a, alcohol and anhydride: A, L, Chapter 5. b, acetone in heavy water: H, Chapter 6. c, glucose closes a ring: A, Chapter 2. d, retinal and a lysine: A, L, Chapter 3. e, propanal with itself: H, E, H, L with a star, Chapter 7. "
            "f, two rings from two pieces: H, E, H, E, H, L with a star, Chapter 8. g, an acetal in water: L, A, L, Chapter 2. h, an ester with itself: H, E, L, H, Chapter 7. i, a thiol goes again: H, L with a star, Chapter 8. j, nylon in strong acid: A, L, Chapter 5.")
def table(c):
    page(c, FULL, H)
    top = 2.54 * H - 0.05
    say(c, 6.35, top - 0.3, "the word", "mutedtext", "right")
    say(c, 13.2, top - 0.3, "Chapter", "mutedtext", "left")
    for k, (name, words, letters, n) in enumerate(ROWS):
        y = top - 0.95 - 0.765 * k
        if k % 2 == 0:
            panel(c, 0.05, y - 0.37, 13.41, y + 0.37, fill="#F1F5F9", colour="#F1F5F9")
        say(c, 0.4, y, r"\textbf{" + name + "}")
        say(c, 0.8, y, words, "ink", "right")
        word(c, letters, 6.6, y, 0.24)
        say(c, 12.6, y, str(n))
