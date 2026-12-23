"""O1, Chapter 9, fig:eli-answer-rings. The stable chairs of the four rings of the problem."""

from _o1_09 import GO, OUT, RIGHT, WRONG, chair, page, ring, words

from chb.figlib import FULL, figure

BULK = r"\mathrm{C(CH_3)_3}"
# the large group is flat on the atom 3; the place of bromine, the two neighbours of this place, and whether the ring is turned over
FOUR = (("A", 5, "flat", (4, 0), True), ("B", 5, "up", (4, 0), True), ("C", 4, "flat", (3, 5), False), ("D", 4, "up", (3, 5), False))


@figure("o1-09-answer-four-rings", size=(FULL, 3.5), kind="structure",
        alt="Four chairs, A to D, each with the tert-butyl group in a flat place. In A and C the bromine atom is flat, and no hydrogen atom stands opposite to it: slow. In B and D the bromine atom stands "
            "upright, and an upright hydrogen atom on each neighbour points the other way: fast. In D one of these neighbours carries the tert-butyl group.")
def answer_rings(c):
    page(c, FULL, 3.5)
    for i, (name, k, what, beside, flip) in enumerate(FOUR):
        place = ring(turn=-12 if flip else 16, tilt=20, flip=flip)
        x, y = 3.5 + 6.6 * (i % 2), 6.95 - 4.4 * (i // 2)
        h = GO if what == "up" else "ink"
        chair(c, x, y, place, [(3, "flat", BULK, "ink", 0.8), (k, what, r"\mathrm{Br}", OUT, 1.25)] + [(j, "up", r"\mathrm{H}", h, 0.95) for j in beside])
        words(c, x - 3.1, y + 1.4, name)
        words(c, x + 1.6, y - 2.05, "Br upright: fast" if what == "up" else "Br flat: slow", RIGHT if what == "up" else WRONG)
