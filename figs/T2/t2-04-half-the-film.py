"""T2, Chapter 4, fig:mfx-half-the-film. Two films with the same two sides; the second is half as thick and has twice the flux."""

from _t2 import GREY, MOLECULES, flux, hatch, page, words

from chb.figlib import FULL, figure


@figure("t2-04-half-the-film", size=(FULL, 2.3), kind="drawing",
        alt="Two films between the same wet side and the same dry side. The second is half as thick, its line is twice as steep, "
            "and it has two arrows in place of one.")
def views(c):
    page(c, FULL, 2.3)
    for x, w, n in ((0.8, 4.4, 1), (8.2, 2.2, 2)):
        hatch(c, x, 1.0, x + w, 2.9)
        c.path([(x - 0.6, 5.0), (x, 5.0), (x + w, 3.5), (x + w + 0.6, 3.5)], color=MOLECULES, width=2.0)
        c.segment((x, 2.9), (x, 5.0), color=GREY, width=0.6, dash="dashed")
        c.segment((x + w, 2.9), (x + w, 3.5), color=GREY, width=0.6, dash="dashed")
        for i in range(n):
            y = 1.95 if n == 1 else 1.55 + 0.8 * i
            flux(c, (x - 0.5, y), (x + w + 0.7, y), "molecules", width=1.5)
        c.arrow((x, 0.75), (x + w, 0.75), color="ink", width=0.7, both=True)
    c.text((3.0, 0.75), r"$\delta$", pos="below", gap=3)
    c.text((9.3, 0.75), r"$\delta/2$", pos="below", gap=3)
    words(c, 3.0, 5.4, "one flux")
    words(c, 9.3, 5.4, "twice the flux")
