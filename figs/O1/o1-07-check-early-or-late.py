"""O1, Chapter 7, fig:hil-check-early-or-late. Three steps in the model of two parabolas: level, downhill and uphill."""

from _o1_07 import HILL, crossing, page, two_curves

from chb.figlib import FULL, figure

OWN = 60
ROWS = (("a", 0), ("b", -110), ("c", 90))
assert [f"{crossing(d, OWN)[0]:.2f}" for _, d in ROWS] == ["0.50", "0.27", "0.69"]


@figure("o1-07-check-early-or-late", size=(FULL, 2.4), kind="energy-profile",
        alt="Three profiles. In a the end is as high as the start and the pass is in the middle. In b the end lies far below the start, with a low pass near the start. In c the "
            "end lies far above the start, with a high pass near the end.")
def three(c):
    page(c, FULL, 2.4)
    for n, (name, d) in enumerate(ROWS):
        x0, wide, y0, k = 0.45 + 4.5 * n, 3.6, 2.6, 0.022
        c.arrow((x0 - 0.3, 0.2), (x0 - 0.3, 5.6), color="ink", width=0.6)
        c.arrow((x0 - 0.3, 0.2), (x0 + wide + 0.2, 0.2), color="ink", width=0.6)
        c.path([(x0 + wide * i / 100, y0 + k * two_curves(d, OWN, i / 100)) for i in range(101)], color=HILL, width=1.7)
        c.text((x0 + 0.05, 5.55), name, pos="right", gap=0)
        c.text((x0 + 0.1, y0), "start", pos="below", gap=6, color="mutedtext")
        c.text((x0 + wide - 0.1, y0 + k * d), "end", pos="above" if d < 0 else "below", gap=8, color="mutedtext")
