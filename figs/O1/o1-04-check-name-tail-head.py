"""O1, Chapter 4, fig:psh-check-tails. Six arrows with numbers, for the check questions of Section 4.1."""

from _o1_04 import page, state, step, words

from chb.figlib import FULL, figure

H = 2.6
ROW = [("hydrogen-chloride-and-water", 1, 0.7, 4.75, 1.0, ()), ("methanal-two-drawings", 1, 7.6, 4.75, 1.1, ()),
       ("ethanoate-two-drawings", 1, 1.0, 1.65, 1.0, (1,)), ("water-and-tertiary-cation", 1, 7.6, 1.65, 1.0, ())]
NUMBERS = [(1.85, 5.35), (3.7, 5.4), (8.8, 4.05), (2.08, 1.0), (2.08, 2.4), (9.2, 2.1)]


@figure("o1-04-check-name-tail-head", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Four drawings with six numbered arrows. A: water and hydrogen chloride, 1 from a lone pair of oxygen to hydrogen, 2 from "
            "the line to chlorine. B: methanal, 3 from the double bond to oxygen. C: the ethanoate ion, 4 from a lone pair of the "
            "oxygen atom with the minus sign to the place beside it, 5 from the double bond to the other oxygen atom. D: water "
            "and a carbon atom with a plus sign, 6 from a lone pair of water to carbon.")
def check(c):
    page(c, FULL, H)
    for (name, k, x, y, b, letters), t in zip(ROW, "ABCD", strict=True):
        state(c, step(name), k, x, y, bond=b, letters=letters)
        words(c, 0.3 if x < 6 else 6.9, y + 1.1, t, "accent")
    for n, p in enumerate(NUMBERS):
        words(c, *p, str(n + 1), "accent")
