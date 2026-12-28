"""T3, Chapter 1, fig:www-look-here-first. One process with its line, a product of 1 kg and a heap of 5 kg."""

from _t3 import GONE, page, process, ruler, says, words
from chb.figlib import FULL, figure


@figure("t3-01-look-here-first", size=(FULL, 2.15), kind="drawing",
        alt="A box with the words the process stands inside a dotted line. Two arrows come in from the left, for what we buy and "
            "for the solvent, 4 kg and 2 kg. An arrow leads to the right to four blue-grey squares, the product of 1 kg. Below the "
            "box lies an ochre heap of twenty hatched squares, 5 kg that nobody ordered. One square is 0.25 kg.")
def views(c):
    page(c, FULL, 2.15)
    p = process(c, 6.4, 4.3, "the process", goes_in=["raw materials 4 kg", "solvent 2 kg"], product="product 1 kg", waste=5, one=0.25, a=0.36, base=8)
    _, r, t, f = p["heap"]
    words(c, r + 0.35, (t + f) / 2 + 0.2, ["the heap 5 kg:", "what nobody ordered"], pos="right", colour=GONE)
    ruler(c, 0.5, 1.8, "0.25 kg", 0.36)
    says(c, 13.2, 0.35, "our round numbers")
