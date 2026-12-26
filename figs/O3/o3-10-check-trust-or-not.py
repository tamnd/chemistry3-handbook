"""O3, Chapter 10, fig:may-check-trust. Five questions to the equation."""

from _o3_10 import GREY, box, ion, page, words

from chb.figlib import FULL, figure

H = 2.9
FIVE = (("A", "One partner, foretold half-life 0.13 s.", "Is it over at once?"),
        ("B", r"Two partners, foretold $k = 300$ and $k = 900$.", "Is the second one quicker?"),
        ("C", r"A hot cation, foretold $\lg k = 12$.", r"Is $k$ really $10^{12}$ L/(mol s)?"),
        ("D", "A partner with three large arms at its nitrogen atom.", r"Is $k$ the one from $N$ of its slim cousin?"),
        ("E", "A partner and a cation, both outside the reference sets.", r"How large is $k$, to a power of ten?"))


@figure("o3-10-check-trust-or-not", size=(FULL, H), kind="drawing",
        alt="Five cards. A: half-life 0.13 s, is it over at once? B: foretold k of 300 and 900, is the second one quicker? C: foretold lg k = 12, is that k? D: a partner with "
            "three large arms, has it the k of its slim cousin? E: a pair from outside the reference sets, how large is k to a power of ten?")
def five(c):
    page(c, FULL, H)
    for k, (letter, fact, question) in enumerate(FIVE):
        y = 6.6 - 1.42 * k
        box(c, 0.15, y - 0.62, 13.3, y + 0.62, GREY, 0.95)
        ion(c, 0.75, y, letter, GREY)
        words(c, 1.35, y + 0.24, fact, pos="right")
        words(c, 1.35, y - 0.26, question, "mutedtext", "right")
