"""P6, Chapter 11, fig:rdf-lab-paper. The page for the paper way of the lab: a part of a tray in its true size."""

from _p6_11 import ENERGY, FILL, FULL, GREY, MARK, PAPER, SMALL, TEN, WAY, page, rect, tint, words

from chb.figlib import figure


@figure("p6-11-lab-paper", size=(FULL, 3.6), kind="drawing",
        alt="A sheet with about 150 round beads of 6 millimetres, each with a dot in its middle, at random places. Ten beads "
            "are red and carry the numbers 1 to 10. A scale bar of 20 millimetres stands under them.")
def fig(c):
    page(c, FULL, 3.6)
    k = 0.1
    x0, y0 = 0.73, 0.75
    rect(c, x0, y0, x0 + 12, y0 + 8.05, color=GREY, width=1.0)
    low, high = 20, 100.5
    shown = 0
    for i, (x, y) in enumerate(PAPER):
        if low + 3 <= y <= high - 3:
            q, hot = (x0 + k * x, y0 + k * (y - low)), i in TEN
            c.circle(q, 0.3, color=ENERGY if hot else WAY, width=0.8, fill=tint(ENERGY, 0.75) if hot else None, layer=FILL)
            c.circle(q, 0.035, color=None, fill="ink", layer=MARK)
            shown += 1
    print("shown", shown, "of", sum(low <= y <= high for _, y in PAPER), "need", min(PAPER[i][1] for i in TEN), max(PAPER[i][1] for i in TEN))
    for n, i in enumerate(TEN, 1):
        x, y = PAPER[i]
        words(c, x0 + k * x + 0.02, y0 + k * (y - low) + 0.15, str(n), size=SMALL, color=ENERGY)
    c.segment((x0, 0.35), (x0 + 2.0, 0.35), width=1.8)
    for x in (x0, x0 + 2.0):
        c.segment((x, 0.25), (x, 0.45), width=1.2)
    words(c, x0 + 2.2, 0.35, "20 mm", pos="right")
