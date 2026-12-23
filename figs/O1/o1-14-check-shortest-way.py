"""O1, Chapter 14, fig:map-check-way. Three pairs of families for the check question."""

from _o1_14 import FAMILY, box, page, words

from chb.figlib import FULL, figure

H = 1.5


PAIRS = (("alkyne", "epoxide"), ("alcohol", "alkane"), ("alkane", "carbonyl"))


@figure("o1-14-check-shortest-way", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three rows. a: from alkyne to epoxide. b: from alcohol to alkane. c: from alkane to a molecule with C=O. Between the two "
            "boxes of each row there is an arrow of dashes with a question mark.")
def check_shortest_way(c):
    page(c, FULL, H)
    for k, (a, b) in enumerate(PAIRS):
        y = 3.2 - 1.25 * k
        words(c, 0.6, y, f"{'abc'[k]})", "mutedtext")
        box(c, 2.6, y, 2.4, 0.7, FAMILY[a])
        box(c, 11.0, y, 2.4, 0.7, FAMILY[b])
        c.arrow((4.0, y), (9.6, y), color="muted", width=1.0, dash="dashed")
        c.circle((6.8, y), 0.27, fill="white", color="muted", width=0.8)
        c.text((6.8, y), "?")
