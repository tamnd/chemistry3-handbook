"""A2, Chapter 10, fig:crs-two-chains. The computed COSY map of an ester C6H12O2 with two chains, for a problem."""

from _a2_10 import FULL, PROTON, STRUT, Signal, computed_cosy, figure, page


@figure("a2-10-problem-two-chains", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="A computed COSY map with the signals a 4.12, b 2.28, c 1.65, d 1.25 and e 0.95 on the diagonal. Spots join a with d, b with c and c with e, on both "
            "sides of the diagonal. At the right stands the list of the five signals.")
def chains(c):
    page(c, FULL, 3.2)
    signals = [Signal(4.12, 2, ((7.1, 3),)), Signal(2.28, 2, ((7.4, 2),)), Signal(1.65, 2, ((7.4, 5),)), Signal(1.25, 3, ((7.1, 2),)),
               Signal(0.95, 3, ((7.4, 2),))]
    computed_cosy(c, (1.7, 7.9, 1.25, 6.6), signals, "abcde", ("ad", "bc", "ce"), 0.5, 4.5, (4, 3, 2, 1))
    for k, words in enumerate(("a\\quad 4.12 (q, 2H)", "b\\quad 2.28 (t, 2H)", "c\\quad 1.65 (m, 2H)", "d\\quad 1.25 (t, 3H)", "e\\quad 0.95 (t, 3H)")):
        c.text((9.7, 5.7 - 0.65 * k), STRUT + words, pos="right", gap=0, color=PROTON)
