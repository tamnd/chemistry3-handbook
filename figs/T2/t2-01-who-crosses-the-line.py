"""T2, Chapter 1, fig:stw-who-crosses-the-line. Ten walkers left of a line and four right of it, and the coin of each."""

from _t2 import GREY, MOLECULES, SUGAR, tint, words
from _t2_01 import BACK, MARK, page, rect

from chb.figlib import FULL, figure


@figure("t2-01-who-crosses-the-line", size=(FULL, 2.75), kind="particles",
        alt="Left of a line stand ten molecules, right of it four. From five on the left an arrow goes over the line, from two on the "
            "right an arrow comes back. The count says five minus two is three.")
def views(c):
    page(c, FULL, 2.75)
    rect(c, 1.0, 1.5, 6.7, 6.2, colour=GREY, fill=MOLECULES, k=0.86, width=0.9, layer=BACK)
    rect(c, 6.7, 1.5, 12.4, 6.2, colour=GREY, fill=MOLECULES, k=0.95, width=0.9, layer=BACK)
    c.segment((6.7, 1.2), (6.7, 6.5), color="ink", width=1.6, dash="dashed")
    for i in range(5):
        y = 2.0 + 0.92 * i
        for x, s in ((5.6, 1), (2.9, -1)):
            c.circle((x, y), 0.19, fill=MOLECULES, color=MOLECULES, width=0.8, layer=MARK)
            c.arrow((x + 0.28 * s, y), (x + (1.55 if s > 0 else 0.95) * s, y), color=MOLECULES if s > 0 else tint(GREY, 0.2), width=1.5 if s > 0 else 0.9)
    for i in range(2):
        y = 2.46 + 2.76 * i
        for x, s in ((8.2, -1), (10.6, 1)):
            c.circle((x, y), 0.19, fill=SUGAR, color=SUGAR, width=0.8, layer=MARK)
            c.arrow((x + 0.28 * s, y), (x + (1.9 if s < 0 else 0.95) * s, y), color=SUGAR if s < 0 else tint(GREY, 0.2), width=1.5 if s < 0 else 0.9)
    words(c, 3.85, 6.55, "ten molecules")
    words(c, 9.55, 6.55, "four molecules")
    words(c, 3.85, 1.1, "5 go over the line", colour=MOLECULES)
    words(c, 9.55, 1.1, "2 come back", colour=SUGAR)
    words(c, 6.7, 0.5, "5 − 2 = 3 more to the right than to the left")
