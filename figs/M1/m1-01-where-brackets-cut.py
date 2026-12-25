"""M1, Chapter 1, fig:btl-where-brackets-cut. One chain of PET and three places for the brackets."""

from _m1_01 import LEAN, ONE, PET, THREE, TWO, Strip, page, words

from chb.figlib import FULL, figure


@figure("m1-01-where-brackets-cut", size=(FULL, 3.35), kind="structure",
        alt="Three rows with the same piece of a PET chain. In the first row the brackets begin at an oxygen atom beside a carbonyl group. In the second row they cut between the two CH2 groups. "
            "In the third row they cut between a ring and a carbonyl group. Each bracket holds C10H8O4.")
def cuts(c):
    page(c, FULL, 3.35)
    chain = PET * 2
    for k, (i, colour) in enumerate(((2, ONE), (4, TWO), (6, THREE))):       # CH2|CH2, then O|CO, then ring|CO
        part = 0.42 if i == 4 else 0.5
        s = Strip(c, chain, 5.2, 7.1 - 2.75 * k, bond=0.58, turn=LEAN, centre=True)
        s.window(i, i + 7, colour, pad=0.3, line=False, part=part)
        s.bracket(i, i + 7, "n", pad=0.3, part=part)
        words(c, 11.75, 7.1 - 2.75 * k, "C₁₀H₈O₄", colour)
