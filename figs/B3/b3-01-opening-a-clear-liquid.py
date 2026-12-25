"""B3, Chapter 1, fig:tfp-opening. A glass with a clear liquid, and four kinds of molecules that may be the one that does the work."""

from _b3 import EDGE, GREY, WATER, page
from _b3_01 import chain, glass, helix, lines, panel, sugars, words
from chb.figlib import FULL, figure


@figure("b3-01-opening-a-clear-liquid", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A glass with a clear liquid stands on a table. Lines go from a drop of it to four cards with a chain of protein, a thread of RNA, a double strand of DNA and a chain of sugar rings. Each card has a question mark.")
def opening_a_clear_liquid(c):
    page(c, FULL, 2.75)
    c.segment((0.2, 0.95), (4.7, 0.95), color=EDGE, width=1.6)
    glass(c, 2.3, 1.0, 2.7, 3.6, 0.66)
    c.circle((3.1, 2.6), 0.14, color=EDGE, width=1.0)
    for y in (6.35, 0.55):
        c.segment((3.2, 2.6 + (0.1 if y > 3 else -0.1)), (5.35, y), color=GREY, width=0.7, dash="dashed")
    lines(c, 2.3, 5.75, ["What in here", "changes a cell?"])
    panel(c, 5.35, 0.4, 13.4, 6.5, WATER, 0.75)
    for k, (name, draw) in enumerate((("protein", lambda y: chain(c, 8.0, y, 3.4)), ("RNA", lambda y: helix(c, 8.0, y - 0.05, 3.4, one=True)),
                                      ("DNA", lambda y: helix(c, 8.0, y, 3.4)), ("chain of sugars", lambda y: sugars(c, 8.25, y, 6)))):
        y = 5.7 - 1.48 * k
        words(c, 5.65, y, name, "right")
        draw(y)
        words(c, 12.6, y, "?", size="Large")
        if k:
            c.segment((5.6, y + 0.74), (13.15, y + 0.74), color="white", width=1.4)
