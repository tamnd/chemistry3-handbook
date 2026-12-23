"""O1, Chapter 3, fig:whe-ethanoate. The two drawings of the ethanoate ion and the ion with its equal bonds."""

from _o1_03 import RICH, heads, mixed, molecules, page, state, words

from chb.figlib import FULL, figure

COLOURS = "real"
ION = molecules.mechanism("mechanisms/ethanoate-two-drawings.yaml")


@figure("o1-03-ethanoate-two-drawings-again", size=(FULL, 1.9), kind="mechanism",
        alt="The ethanoate ion. First drawing: a double bond to the upper oxygen and a minus on the lower one, with two curved arrows. After a sign with two "
            "heads the second drawing with the double bond and the minus exchanged. On the right the ion with a full and a dashed line to each oxygen "
            "atom, a pale red spot on both, and one half of a minus at each.")
def ethanoate(c):
    page(c, FULL, 1.9)
    y = 2.85
    d, _ = state(c, ION, 1, 0.5, y, letters=(1,))
    x = heads(c, d.box[2] + 0.55, y)
    e, _ = state(c, ION, 2, x + 0.4, y, letters=(1,))
    words(c, (d.box[0] + e.box[2]) / 2, 0.45, "two drawings", "mutedtext")
    c.segment((8.2, 1.1), (8.2, 4.5), color="light", width=0.8)
    top, low = mixed(c, 10.6, y, 0.5, 0.95)
    for p in (top, low):
        words(c, p[0] + 0.75, p[1], r"$-\frac{1}{2}$", RICH)
    words(c, 10.7, 0.45, "one ion", "mutedtext")
