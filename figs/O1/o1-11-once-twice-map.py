"""O1, Chapter 11, fig:cjg-once-twice. Propyne with three partners, one addition and two."""

from _o1_11 import centred, page, way, words

from chb.figlib import FULL, figure

H = 3.15
ROWS = [(r"$\mathrm{H_2}$", ("propene", "propene"), ("propane", "propane")),
        (r"$\mathrm{HBr}$", ("2-bromopropene", "2-bromopropene"), ("2-2-dibromopropane", "2,2-dibromopropane")),
        (r"$\mathrm{Br_2}$", ("1e-1-2-dibromopropene", "(E)-1,2-dibromopropene"), ("1-1-2-2-tetrabromopropane", "1,1,2,2-tetrabromopropane"))]


@figure("o1-11-once-twice-map", size=(FULL, H), aspect="auto", kind="structure",
        alt="Propyne on the left and three rows of arrows. With hydrogen: propene, then propane. With hydrogen bromide: 2-bromopropene, then "
            "2,2-dibromopropane. With bromine: (E)-1,2-dibromopropene, then 1,1,2,2-tetrabromopropane.")
def once_twice(c):
    page(c, FULL, H)
    words(c, 6.9, 7.55, "after one addition", "mutedtext")
    words(c, 11.15, 7.55, "after two", "mutedtext")
    centred(c, "propyne", 1.35, 4.0)
    words(c, 1.35, 3.5, "propyne", "mutedtext")
    c.segment((2.75, 1.55), (2.75, 6.45), color="ink", width=0.8)
    c.segment((2.45, 4.0), (2.75, 4.0), color="ink", width=0.8)
    for k, (partner, once, twice) in enumerate(ROWS):
        y = 6.45 - 2.45 * k
        way(c, 2.75, y, 2.6, partner)
        way(c, 8.5, y, 0.9)
        for x, (name, text) in ((6.9, once), (11.15, twice)):
            centred(c, name, x, y)
            words(c, x, y - (0.95, 1.05, 1.2)[k], text, "mutedtext")
