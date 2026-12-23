"""O1, Chapter 6, fig:mir-not-stay. Ibuprofen changes one way in the body, thalidomide both ways."""

from _o1_06 import GREY, ONE, OTHER, broad, grey, mid, named, page, words

from chb.figlib import FULL, figure, molecules


@figure("o1-06-a-hand-that-does-not-stay", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="Above, (R)-ibuprofen with a broad arrow to (S)-ibuprofen, 63 percent on average. Below, (R)-thalidomide and (S)-thalidomide with broad "
            "arrows both ways, half of the way in about one hour in serum.")
def stay(c):
    page(c, FULL, 3.1)
    left, right, m = 2.7, 10.75, 6.73
    for y, name, records in ((6.15, "ibuprofen", ("structures/ibuprofen-r.yaml", "structures/ibuprofen-s.yaml")),
                             (2.25, "thalidomide", ("structures/thalidomide-r.yaml", "structures/thalidomide-s.yaml"))):
        for x, hand, colour, record in ((left, "R", OTHER, records[0]), (right, "S", ONE, records[1])):
            mid(c, molecules.structure(record), x, y, 0.62)
            words(c, x, y - 1.6, named(hand, name), colour)
    broad(c, (m - 0.75, 6.1), (m + 0.75, 6.1), 0.3)
    words(c, m, 6.8, r"in the body, by an enzyme")
    grey(c, m, 5.45, r"63 \% on average")
    broad(c, (m - 0.75, 2.5), (m + 0.75, 2.5), 0.3)
    broad(c, (m + 0.75, 1.95), (m - 0.75, 1.95), 0.3)
    words(c, m, 3.25, "in water and in serum")
    grey(c, m, 1.25, "half of the way in about 1 hour")
    c.segment((0.3, 4.1), (13.1, 4.1), color="light", width=0.8)
    c.fixed = 0
