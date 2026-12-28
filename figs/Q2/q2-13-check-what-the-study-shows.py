"""Q2, Chapter 13, fig:aga-check-study. For the check: five sentences for the summary of the study."""
from _q2_13 import FULL, HYBRID, figure, lines, page, sign

SENTENCES = ("In the gas at 298 K alanine is a mixture of several shapes.", "Shape I has 49.7 percent.", "The shapes with a free hydrogen on the far side lie too high to be seen.",
             "Our calculation shows that the measurement of 2004 missed ten shapes.", "By $E$ shape IIa lies 0.4 kJ/mol above shape I, by $G$ at 298 K 2.9 kJ/mol.")


@figure("q2-13-check-what-the-study-shows", size=(FULL, 2.0), kind="drawing",
        alt="Five sentences. A: in the gas at 298 K alanine is a mixture of several shapes. B: shape I has 49.7 percent. C: the shapes with a free hydrogen on the far side lie too high to be seen. D: our calculation shows that the measurement of 2004 missed ten shapes. E: by E shape IIa lies 0.4 kilojoules per mole above shape I, by G at 298 K 2.9.")
def chart(c):
    page(c, FULL, 2.0)
    for k, words in enumerate(SENTENCES):
        y = 4.55 - 0.98 * k
        sign(c, 0.45, y, "ABCDE"[k], color=HYBRID, r=0.24)
        lines(c, 0.95, y, words, pos="right", size="footnotesize")
        if k:
            c.segment((0.2, y + 0.49), (13.2, y + 0.49), color="light", width=0.7)
