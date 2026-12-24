"""O2, Chapter 13, fig:sug-chitin. Two units of cellulose and two of chitin."""

from _o2_13 import OUT, disc, page, pair, panel, say

from chb.figlib import FULL, figure

H = 3.1


@figure("o2-13-chitin-one-group-more", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two rows. Above, two units of cellulose, each with OH at carbon 2. Below, two units of chitin with the same bonds between them. At carbon 2 stands NHCOCH3, in brown.")
def chitin(c):
    page(c, FULL, H)
    for y0, kind, words, note in ((4.0, "cellobiose", "cellulose", "OH at carbon 2"), (0.05, "chitin", "chitin", "an amide at carbon 2")):
        panel(c, 0.05, y0, 13.41, y0 + 3.8)
        ink = {2: OUT}
        a, b, o = pair(c, 5.3, y0 + 1.95, kind, 1.0, 1.7, mark=False, left={"leave": [(4, "down")], "colours": ink}, right={"leave": [(1, "up")], "colours": ink})
        for r in (a, b):
            disc(c, r[2], OUT)
        for p, d in ((a[4], -1), (b[1], 1)):
            c.segment(p, p + (0.5 * d, -0.45), color="ink", width=1.0, dash="dotted")
        say(c, 0.3, y0 + 3.4, words, pos="right")
        say(c, 0.3, y0 + 2.95, note, OUT, "right")
