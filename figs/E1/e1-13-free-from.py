"""E1, Chapter 13, fig:cla-free-from. Three packs with the same two words and three different meanings."""

from _e1 import page
from _e1_13 import BACK_SIDE, CAN, FRONT, front, note

from chb.figlib import FULL, figure

PACKS = (("chocolate", ("free from", "milk"), "box", FRONT, ("a help: chocolate", "often has milk")),
         ("water", ("free from", "fat"), "bottle", CAN, ("true and empty: no", "water has fat")),
         ("face cream", ("free from", "lead"), "tube", BACK_SIDE, ("the law forbids it", "to all makers")))


@figure("e1-13-free-from", size=(FULL, 2.35), kind="drawing",
        alt="Three packs. Chocolate, free from milk: a help, because chocolate often has milk. Water, free from fat: true and empty, because no water has "
            "fat. Face cream, free from lead: the law forbids it to all makers.")
def three(c):
    page(c, FULL, 2.35)
    for k, (name, words, kind, colour, say) in enumerate(PACKS):
        x = 0.75 + 4.4 * k
        front(c, x, 1.75, 3.2, 3.65, name, words, colour, kind=kind)
        note(c, x + 1.6, 0.85, say, "center", colour)
