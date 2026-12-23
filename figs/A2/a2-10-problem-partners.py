"""A2, Chapter 10, fig:crs-partners. The computed COSY map of an ester C5H10O2, for a problem."""

from _a2_10 import FULL, PROTON, STRUT, Signal, computed_cosy, figure, page


@figure("a2-10-problem-partners", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="A computed COSY map with the signals a 4.02, b 2.04, c 1.65 and d 0.94 on the diagonal. Spots join a with c and c with d, on both sides of the "
            "diagonal. At the right stands the list of the four signals.")
def partners(c):
    page(c, FULL, 3.2)
    signals = [Signal(4.02, 2, ((6.7, 2),)), Signal(2.04, 3), Signal(1.65, 2, ((7.0, 5),)), Signal(0.94, 3, ((7.4, 2),))]
    computed_cosy(c, (1.7, 7.9, 1.25, 6.6), signals, "abcd", ("ac", "cd"), 0.5, 4.5, (4, 3, 2, 1))
    for k, words in enumerate(("a\\quad 4.02 (t, 2H)", "b\\quad 2.04 (s, 3H)", "c\\quad 1.65 (m, 2H)", "d\\quad 0.94 (t, 3H)")):
        c.text((9.7, 5.4 - 0.65 * k), STRUT + words, pos="right", gap=0, color=PROTON)
