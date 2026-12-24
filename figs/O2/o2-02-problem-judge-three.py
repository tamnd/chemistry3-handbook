"""O2, Chapter 2, fig:add-problem-judge. Three drawings of one step by students. A and C are wrong on purpose, so their arrows are not from a record. B is from
the record."""

from _o2_02 import FULL, bent, card, corner, figure, page, record, sk, st, tag, word

GOOD = record("water-and-protonated-acetone")
H = 2.3


def lines(c, o, a, first, start, rise=-0.3):
    """The two arrows of a wrong frame: from a pair to its aim, and from the second line of C=O to oxygen."""
    bent(c, start, first, rise=rise)
    bent(c, (a[0] - 0.12, (a[1] + o[1]) / 2 - 0.05), (o[0] - 0.28, o[1] - 0.1), rise=0.3)


@figure("o2-02-problem-judge-three", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three frames with the word acid. A: a hydroxide ion gives a pair to the carbon atom of acetone. B: a water molecule gives a pair to the carbon atom of acetone with a proton on its "
            "oxygen atom. C: a water molecule gives a pair to the oxygen atom of acetone with a proton.")
def judge(c):
    page(c, FULL, H)
    for k, letter in enumerate("ABC"):
        x0 = 0.05 + 4.49 * k
        card(c, x0, 0.05, x0 + 4.37, 5.75)
        tag(c, x0 + 0.4, 5.35, letter)
        corner(c, x0 + 4.27, 5.65, "acid")
        y = 2.7
        if letter == "A":
            d = sk(c, "acetone", x0 + 1.4, y, bond=0.8)
            o, a = d.atom(4), d.atom(2)
            c.text((x0 + 3.55, y + 0.1), r"$\mathrm{HO}^{-}$")
            lines(c, o, a, (a[0] + 0.14, a[1] + 0.04), (x0 + 3.15, y + 0.15))
        elif letter == "B":
            st(c, GOOD, 1, x0 + 2.2, y, bond=0.8)
        else:
            _, f = st(c, GOOD, 1, x0 + 2.2, y, bond=0.8, arrows=False)
            lines(c, f(3), f(2), (f(3)[0] + 0.28, f(3)[1] + 0.02), (f(6)[0] - 0.12, f(6)[1] + 0.27))
