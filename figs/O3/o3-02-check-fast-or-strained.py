"""O3, Chapter 2: check fast or strained."""

from _o3_02_draw import FULL, page, blank, frame, LARGE_RING, lines, words, figure


@figure("o3-02-check-fast-or-strained", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Four sentences on cards, with an empty line after each. A: a molecule with more than 400 kilojoules per mole of "
            "strain can be kept at room temperature. B: of two rings, the one with more strain always opens first. C: in the "
            "propellane most of the strain is gone at the pass. D: a strained ring gives more heat in the flame than its free "
            "groups.")
def check_fast_or_strained(c):
    page(c, FULL, 2.45)
    cards = [("A", ["A molecule with more than 400 kJ/mol", "of strain can be kept at room temperature."]), ("B", ["Of two rings, the one with more strain", "always opens first."]),
             ("C", ["In the propellane most of the strain", "is gone at the pass."]), ("D", ["A strained ring gives more heat in the", "flame than its free groups."])]
    for k, (a, t) in enumerate(cards):
        y = 5.4 - 1.42 * k
        frame(c, 0.2, y - 0.58, 9.0, y + 0.58)
        words(c, 0.6, y, r"\textbf{" + a + "}", LARGE_RING)
        lines(c, 1.05, y, t, pos="right")
        blank(c, 9.4, y - 0.2, 3.7)
    words(c, 11.25, 0.28, "allowed, forbidden or neither?", "mutedtext")
