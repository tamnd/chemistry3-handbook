"""O1, Chapter 8, fig:sub-evidence. Four kinds of evidence, and what each one says for the two ways."""

from _o1_08 import CENTRE, IN, page, tint, words

from chb.figlib import FULL, figure

ROWS = (("rate", "more partner, faster", "more partner, no change"), ("hand", "all turned", "both hands, the turned one leads"),
        ("skeleton", "never changes", "can change"), ("solvent", "best without O-H", "much faster with more water"), ("branches", "slower", "faster"))


@figure("o1-08-evidence-table", size=(FULL, 2.2), kind="drawing",
        alt="A table with five rows. Rate: with more partner SN2 is faster and SN1 does not change. Hand: all turned, or both hands with more of the turned one. Skeleton: never "
            "changes, or can change. Solvent: best without O-H, or much faster with more water. Branches at the carbon atom: slower, or faster.")
def evidence_table(c):
    page(c, FULL, 2.2)
    xs = (0.4, 2.9, 7.5)
    c.polygon([(2.7, 0.2), (7.2, 0.2), (7.2, 5.3), (2.7, 5.3)], fill=tint(IN, 0.9), color=None)
    c.polygon([(7.3, 0.2), (13.1, 0.2), (13.1, 5.3), (7.3, 5.3)], fill=tint(CENTRE, 0.88), color=None)
    words(c, xs[1], 4.85, "SN2: one step", IN, "right")
    words(c, xs[2], 4.85, "SN1: two steps", CENTRE, "right")
    for k, row in enumerate(ROWS):
        y = 4.0 - 0.8 * k
        c.segment((0.3, y + 0.4), (13.1, y + 0.4), color=tint("ink", 0.7), width=0.6)
        for x, t in zip(xs, row, strict=True):
            words(c, x, y, t, "mutedtext" if x == xs[0] else "ink", "right")
