"""O3, Chapter 3: check which pair lends."""

from _o3_03_draw import FULL, page, EMPTY_INK, end, FULL_INK, words, figure


@figure("o3-03-check-which-pair-lends", size=(FULL, 2.05), aspect="auto", kind="structure",
        alt="Four drawings of a molecule from the end, A to D, each with one blue front bond and one orange back bond. In A "
            "they stand 180 degrees apart, in B 67, in C they hide each other, and in D they stand 180 degrees apart, and the "
            "orange bond goes to fluorine.")
def check_which_pair_lends(c):
    page(c, FULL, 2.05)
    for k, (name, turn, i, g) in enumerate((("A", 60, 1, "H"), ("B", 67, 0, "H"), ("C", 0, 0, "H"), ("D", 60, 1, "F"))):
        x = 1.75 + 3.37 * k
        ink = {(s, j): "#B8BDC6" for s in "fb" for j in range(3)}
        ink["f", 0], ink["b", i] = FULL_INK, EMPTY_INK
        back = ["H", "H", "H"]
        back[i] = g
        end(c, x, 2.95, turn, back=back, inks=ink, thick={("f", 0): 2.6, ("b", i): 2.6}, r=0.5, reach=1.25, off=14)
        words(c, x, 0.95, {"A": "180°", "B": "67°", "C": "0°", "D": "180°"}[name], "mutedtext")
        words(c, x, 0.4, name)
