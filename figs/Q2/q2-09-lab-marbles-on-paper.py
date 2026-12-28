"""Q2, Chapter 9, fig:spr-lab-sheet. The sheet of the paper lab: a ruler line for each moment."""

from _q2_09 import BACK, FIELD, FULL, GREY, MARK, SMALL, arrow, page, tint, words

from chb.figlib import figure


@figure("q2-09-lab-marbles-on-paper", size=(FULL, 3.0), kind="drawing",
        alt="A sheet of squared paper. A scale of distance runs along the top from 0.30 to 0.50 nanometre. Each row is a moment. In the first three rows a dot stands at 0.450, "
            "0.448 and 0.444 nanometre, and a short arrow points to the left. The other rows are empty. A tinted strip up to 0.39 has the word push, "
            "the rest the word pull.")
def fig(c):
    page(c, FULL, 3.0)
    x0, x1, top, foot = 2.0, 13.0, 6.1, 0.5
    X = lambda r: x0 + (x1 - x0) * (r - 0.30) / 0.20
    c.path([(X(0.30), foot), (X(0.391), foot), (X(0.391), top), (X(0.30), top)], closed=True, color=None, fill=tint(FIELD, 0.88), layer=BACK)
    for i in range(41):
        c.segment((X(0.30 + 0.005 * i), foot), (X(0.30 + 0.005 * i), top), color=GREY, width=0.25 if i % 2 else 0.5, layer=BACK)
    n = 11
    for i in range(n + 1):
        y = top - (top - foot) * i / n
        c.segment((x0, y), (x1, y), color=GREY, width=0.4, layer=BACK)
    for r in (0.30, 0.35, 0.40, 0.45, 0.50):
        words(c, X(r), top + 0.3, f"{r:.2f}", size=SMALL)
    words(c, 7.5, top + 0.95, "distance / nm")
    words(c, 0.95, top + 0.3, "time / ps", size=SMALL)
    for i in range(n):
        words(c, 1.6, top - (top - foot) * (i + 0.5) / n, f"{0.1 * i:.1f}", size=SMALL)
    for i, r in enumerate((0.45, 0.4484, 0.4436)):
        y = top - (top - foot) * (i + 0.5) / n
        c.circle((X(r), y), 0.13, color="ink", width=0.6, fill="ink", layer=MARK)
        if i:
            arrow(c, (X(r) - 0.2, y), (X(r) - 0.2 - 0.45 * i, y), width=1.2, layer=MARK)
    for r, half, fill in ((0.345, 1.45, tint(FIELD, 0.88)), (0.445, 1.4, "white")):
        c.path([(X(r) - half, 1.0), (X(r) + half, 1.0), (X(r) + half, 1.6), (X(r) - half, 1.6)], closed=True, color=None, fill=fill, layer=BACK)
    words(c, X(0.345), 1.3, "here they push", color=FIELD)
    words(c, X(0.445), 1.3, "here they pull")
