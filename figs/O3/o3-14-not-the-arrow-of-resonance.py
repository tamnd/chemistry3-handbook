"""O3, Chapter 14: not the arrow of resonance."""

from _o3_14_draw import FULL, page, frame, GREY, ion, lines, ring6, words, figure


@figure("o3-14-not-the-arrow-of-resonance", size=(FULL, 3.35), aspect="auto", kind="structure",
        alt="Above, two forms of the ion with the sign of a balance between them, and the words: C6 moves, two kinds of "
            "molecules. Below, the two drawings of benzene with an arrow with two heads between them, and the words: no atom "
            "moves, one kind of molecule.")
def not_the_arrow_of_resonance(c):
    page(c, FULL, 3.35)
    frame(c, 0.1, 4.45, 13.3, 8.4, GREY, 0.97)
    frame(c, 0.1, 0.1, 13.3, 4.05, GREY, 0.97)
    ion(c, "left", (2.0, 6.5), 0.88)
    words(c, 4.35, 6.4, "⇌")
    ion(c, "right", (6.7, 6.5), 0.88)
    lines(c, 9.2, 6.4, ["C6 moves over a pass.", "Two kinds of molecules,", "and each has a history."], "ink", "right")
    for x, k in ((2.0, 0), (6.7, 1)):
        ring6(c, x, 2.07, 1.15, k)
    words(c, 4.35, 2.07, r"$\leftrightarrow$")
    lines(c, 9.2, 2.07, ["No atom moves.", "One kind of molecule,", "with two drawings."], "ink", "right")
