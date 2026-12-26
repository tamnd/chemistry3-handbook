"""M1, Chapter 11, fig:tac-lab-table. The empty table of the data lab, with the given shares of the two samples."""

from _m1_11 import GREY, TRIADS, page, sigma, words
from chb.figlib import FULL, figure


@figure("m1-11-datalab-table", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A table with two rows for the samples L and H. The shares of mm, mr, rr and mmmm are printed. Four columns are empty: the test of the site, the test of the end, sigma, and the foretold mmmm.")
def datalab_table(c):
    page(c, FULL, 2.2)
    xs = [0.2, 1.9, 3.1, 4.2, 5.3, 6.75, 8.35, 9.95, 11.35, 13.25]
    head = ("sample", "$mm$", "$mr$", "$rr$", "$mmmm$", "$2rr/mr$", "$4\\,mm\\,rr/mr^2$", "$\\sigma$", "foretold")
    wide = [0.2, 1.7, 2.8, 3.8, 4.8, 6.3, 7.9, 10.1, 11.3, 13.25]
    for y in (0.6, 1.9, 3.2, 4.6):
        c.segment((wide[0], y), (wide[-1], y), color=GREY, width=1.2 if y > 3 else 0.8)
    for x in wide:
        c.segment((x, 0.6), (x, 4.6), color=GREY, width=0.8)
    for a, b, name in zip(wide, wide[1:], head, strict=False):
        words(c, (a + b) / 2, 3.9, name)
    for y, name in ((2.55, "iPPhomL"), (1.25, "iPPhomH")):
        r = next(q for q in TRIADS if q["sample"] == name)
        for k, v in enumerate((name[-1], f"{r['mm']:.1f}", f"{r['mr']:.1f}", f"{r['rr']:.1f}", f"{r['mmmm']:.1f}")):
            words(c, (wide[k] + wide[k + 1]) / 2, y, v)
    words(c, 0.2, 5.05, "shares in percent", pos="right", colour=GREY)
