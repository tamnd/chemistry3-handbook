"""O1, Chapter 4, fig:psh-three-tails. The three places where an arrow can start."""

from _o1_04 import page, state, step, words

from chb.figlib import FULL, figure

H = 1.6
ROW = [("ammonia-and-oxonium", (), "a lone pair"), ("ethene-and-oxonium", (1, 2), "the second line of C=C"),
       ("tertiary-chloride-opens", (), "a single line")]


@figure("o1-04-three-tails", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three steps. In the first, an arrow starts at the lone pair of ammonia and ends at a hydrogen atom of the oxonium ion. In "
            "the second, an arrow starts at the double bond of ethene. In the third, an arrow starts at the line between carbon "
            "and chlorine and ends at chlorine.")
def three_tails(c):
    page(c, FULL, H)
    for (name, letters, say), x, b in zip(ROW, (0.35, 5.5, 10.1), (0.78, 0.95, 0.95), strict=True):
        d, _ = state(c, step(name), 1, x, 2.4, bond=b, letters=letters)
        words(c, (d.box[0] + d.box[2]) / 2, 0.45, say)
    for x in (4.75, 9.45):
        c.segment((x, 0.3), (x, 3.8), color="light", width=0.8)
