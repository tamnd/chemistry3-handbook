"""O1, Chapter 3, fig:whe-overlay. The two drawings of ethanoate, mixed in five shares."""

from _o1_03 import RIGHT, bar, mixed, page, words

from chb.figlib import FULL, figure

COLOURS = "real"
SHARES = (1, 0.75, 0.5, 0.25, 0)


@figure("o1-03-resonance-overlay", size=(FULL, 1.95), kind="structure",
        alt="Five pictures of the ethanoate ion. From left to right the second line at the upper oxygen gets paler and the one at the lower oxygen gets darker, "
            "and the red of the charge goes the other way. In the frame in the middle both sides are equal. A bar under each picture shows the shares of the "
            "two drawings.")
def overlay(c):
    page(c, FULL, 1.95)
    c.rounded_rect(5.42, 0.12, 7.82, 4.8, 0.12, color=RIGHT, width=1.2)
    for k, s in enumerate(SHARES):
        x = 1.4 + 2.6 * k
        mixed(c, x + 0.2, 3.2, s, 0.78)
        if s:
            bar(c, x - 0.95, x - 0.95 + 1.9 * s, 1.45, 0.3, "accent", 0.2)
        if s < 1:
            bar(c, x - 0.95 + 1.9 * s, x + 0.95, 1.45, 0.3, "accent", 0.85)
        words(c, x, 0.7, rf"${100 * s:.0f}:{100 - 100 * s:.0f}$")
