"""T2, Chapter 9, fig:dst-two-lines-meet. The frame of our column: the curve, the diagonal, two operating lines and the feed line."""

from _t2_09 import FEED, FULL, GREY, LOWER, OUR, UPPER, dot, frame, page, square, words

from chb.figlib import figure


@figure("t2-09-two-lines-meet", size=(FULL, 3.45), kind="graph",
        alt="The square with the curve and the diagonal. The upper line goes from 0.95 on the diagonal down to 0.500 and 0.670. The "
            "steeper lower line goes from 0.05 on the diagonal up to the same point. A dashed line stands upright over the feed.")
def views(c):
    page(c, FULL, 3.45)
    g = square(c, 1.4, 1.4, 6.4)
    frame(c, g, OUR)
    c.path([g(*OUR.meet), g(0, OUR.top(0))], color=UPPER, width=0.9, dash="dotted")
    dot(c, g(*OUR.meet))
    dot(c, g(0, OUR.top(0)), UPPER, r=0.07)
    for x, t in ((OUR.xd, r"$x_\mathrm{D}$"), (OUR.xf, r"$x_\mathrm{F}$"), (OUR.xb, r"$x_\mathrm{B}$")):
        words(c, g(x, x)[0] + 0.15, g(x, x)[1] - 0.2, t, pos="right")
    for v, t, ink in ((7.0, "upper line", UPPER), (5.35, "feed line", FEED), (4.1, "lower line", LOWER)):
        c.segment((8.5, v), (9.2, v), color=ink, width=1.8, dash="dashed" if ink == FEED else "solid")
        words(c, 9.4, v, t, pos="right", colour=ink)
    words(c, 9.4, 6.5, f"$y = {OUR.r / (OUR.r + 1):.3f}\\,x + {OUR.top(0):.3f}$", pos="right")
    words(c, 9.4, 4.85, "$x = 0.500$", pos="right")
    words(c, 9.4, 3.6, f"slope {OUR.slope:.2f}", pos="right")
    words(c, 8.5, 2.5, ["They meet at", f"$x = {OUR.meet[0]:.3f}$ and $y = {OUR.meet[1]:.3f}$."], pos="right")
    words(c, *g(0.015, OUR.top(0) + 0.105), f"{OUR.top(0):.3f}", pos="right", colour=GREY)
