"""O2, Chapter 14, fig:ser-one-link. Glycine, alanine and serine in a row, with two links and two ends."""

from _o2_14 import IN, OUT, goes, link, molecules, page, words

from chb.figlib import FULL, figure

H = 2.35


@figure("o2-14-one-link-two-ends", size=(FULL, H), aspect="auto", kind="structure",
        alt="The chain glycine, alanine, serine as a zigzag. At the left end stands NH3 with a plus, at the right end O with a minus. A band marks each of the two bonds between a C=O "
            "group and a nitrogen atom. Under the chain three brackets name the units Gly, Ala and Ser. The left end has the name N end and the right end the name C end.")
def ends(c):
    page(c, FULL, H)
    d = molecules.skeletal(c, molecules.structure("structures/glycyl-alanyl-serine.yaml"), at=(2.0, 3.3), bond=0.95)
    number = {11: 1, 13: 3, 21: 5, 23: 8, 31: 10, 33: 14, 41: 16}                 # the number in a chain, and the number in the record

    def at(n):
        return d.atom(number[n])

    link(c, at, 1)
    link(c, at, 2)
    for k, name in ((1, "Gly"), (2, "Ala"), (3, "Ser")):
        a, b = at(10 * k + 1)[0], at(10 * k + 3)[0]
        c.path([(a - 0.12, 1.12), (a - 0.12, 0.95), (b + 0.12, 0.95), (b + 0.12, 1.12)], color="ink", width=0.9)
        words(c, (a + b) / 2, 0.6, name)
    words(c, 1.0, 5.45, "N end", IN)
    goes(c, (1.0, 5.15), (1.55, 3.75), IN)
    words(c, 12.4, 5.45, "C end", OUT)
    goes(c, (12.3, 5.15), at(41) + (0.3, 0.35), OUT)
    p, q = (at(13) + at(21)) / 2, (at(23) + at(31)) / 2
    words(c, (p[0] + q[0]) / 2, 5.45, "two links", "accent")
    for r in (p, q):
        goes(c, ((p[0] + q[0]) / 2 + (0.6 if r is q else -0.6), 5.15), r + ((-0.15 if r is q else 0.15), 0.5), "accent")
