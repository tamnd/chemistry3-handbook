"""O2, Chapter 14, fig:ser-pairs. All pairs from two units, in a table."""

from _o2_14 import RIGHT, chain, page, panel, words

from chb.figlib import FULL, figure

H = 2.75
X, Y = (2.75, 8.15, 13.4), (0.15, 2.85, 5.55)


@figure("o2-14-two-units-four-pairs", size=(FULL, H), aspect="auto", kind="structure",
        alt="A table with two rows and two columns. The rows say who gives the acid end, glycine or alanine, and the columns who gives the amine end. The four fields hold the pairs "
            "Gly-Gly, Gly-Ala, Ala-Gly and Ala-Ala, each as a small zigzag with NH3 plus on the left and O minus on the right. The field of Gly-Ala is marked with the word ordered.")
def pairs(c):
    page(c, FULL, H)
    names = ("Gly", "Ala")
    words(c, 1.35, 6.25, "acid end from")
    for j in (0, 1):
        words(c, (X[j] + X[j + 1]) / 2, 6.25, f"amine end from {names[j]}")
        words(c, 1.35, (Y[1 - j] + Y[2 - j]) / 2, names[j])
    for i in (0, 1):
        for j in (0, 1):
            x0, y0 = X[j], Y[1 - i]
            want = (i, j) == (0, 1)
            panel(c, x0 + 0.08, y0 + 0.08, X[j + 1] - 0.08, Y[2 - i] - 0.08, RIGHT if want else "muted", 0.86 if want else 0.97, 1.4 if want else 0.8)
            chain(c, "GA"[i] + "GA"[j], x0 + 0.75, y0 + 1.6, 0.62, left="NH3", right="O-")
            words(c, x0 + 0.35, y0 + 0.4, f"{names[i]}-{names[j]}", RIGHT if want else "ink", "right")
            if want:
                words(c, X[j + 1] - 0.3, y0 + 0.4, "ordered", RIGHT, "left")
