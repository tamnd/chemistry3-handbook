"""Q2, Chapter 10, fig:irn-put-in. What is computed, chosen and missing in a computed curve."""

from _q2_10 import EXACT, FULL, GREY, HYBRID, card, page, words

from chb.figlib import figure

PARTS = ((HYBRID, "computed", ("the place of each line", "the strength of each line", "the motion behind it")),
         (GREY, "chosen by you", ("the method and the set", "the width of a band", "the form of a band", "the scale factor", "the shapes that count")),
         (EXACT, "missing", ("overtones and sums", "Fermi pairs", "the neighbours", "the turning of the molecule", "a slope of the base line", "traces of water")))


@figure("q2-10-what-was-put-in", size=(FULL, 2.35), kind="drawing",
        alt="Three columns. Computed: place, strength and motion of each line. Chosen by you: method and set, width and form of a band, scale factor, "
            "the shapes that count. Missing: overtones and sums, Fermi pairs, the neighbours, the turning of the molecule, a sloping base line, traces of water.")
def fig(c):
    page(c, FULL, 2.35)
    for i, (hue, head, items) in enumerate(PARTS):
        x = 0.1 + 4.35 * i
        card(c, x, 4.95, x + 4.1, 5.65, head, color=hue)
        for j, s in enumerate(items):
            words(c, x + 0.15, 4.45 - 0.72 * j, s, pos="right")
        c.segment((x, 0.4), (x, 4.95), color=hue, width=1.0)
