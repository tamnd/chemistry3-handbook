"""O3, Chapter 6: corners of elimination."""

from _o3_06 import IN, OUT, PASS, RULED_OUT, fragment, lines, page, words

from chb.figlib import FULL, figure


@figure("o3-06-corners-of-elimination", size=(FULL, 2.95), aspect="auto", kind="mechanism",
        alt="A square with a small drawing at each corner. Below left the start with whole bonds to H and X. Above left a carbocation: X has gone. "
            "Below right a carbanion: the proton has gone. Above right the alkene: both have gone. The road along the diagonal breaks "
            "both bonds together.")
def corners_of_elimination(c):
    page(c, FULL, 2.95)
    x0, x1, y0, y1 = 4.35, 9.25, 1.55, 5.75
    c.arrow((x0 + 0.7, y0), (x1 - 0.7, y0), color=IN, width=1.1)
    c.arrow((x0, y0 + 1.25), (x0, y1 - 0.45), color=OUT, width=1.1)
    c.arrow((x0 + 0.85, y1), (x1 - 0.7, y1), color=IN, width=1.1)
    c.arrow((x1, y0 + 1.25), (x1, y1 - 0.45), color=OUT, width=1.1)
    c.arrow((x0 + 0.8, y0 + 0.75), (x1 - 0.8, y1 - 0.75), color=PASS, width=1.5)
    words(c, 6.8, y0 - 0.3, "only C$-$H breaks", IN)
    words(c, 6.8, y1 + 0.3, "then C$-$H", IN)
    c.text((x0 - 0.3, 4.05), r"\rotatebox{90}{only C$-$X breaks}", color=OUT, gap=0)
    c.text((x1 + 0.3, 3.95), r"\rotatebox{90}{then C$-$X}", color=OUT, gap=0)
    c.circle((6.8, 3.65), 0.62, fill="white", color=None)
    lines(c, 6.8, 3.65, ["both", "together"], PASS)
    fragment(c, x0, y0)
    fragment(c, x0, y1, lg=0)
    fragment(c, x1, y0, h=0)
    fragment(c, x1, y1, h=0, lg=0)
    c.text((x0 + 0.64, y1 + 0.16), "$+$", color=IN, gap=0)
    c.text((x1 - 0.64, y0 + 0.16), "$-$", color=RULED_OUT, gap=0)
    lines(c, 2.0, y0, ["the start:", "both bonds whole"], pos="center")
    lines(c, 2.0, y1, ["a carbocation,", "X has gone"], pos="center")
    lines(c, 11.65, y0, ["a carbanion,", "H$^+$ has gone"], pos="center")
    lines(c, 11.65, y1, ["the alkene,", "both have gone"], pos="center")
