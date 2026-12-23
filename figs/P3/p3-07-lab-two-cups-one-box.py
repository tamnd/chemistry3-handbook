"""P3, Chapter 7, fig:pot-lab-two-cups-one-box. Two cups on a tray under one clear box."""

from _p3 import page
from _p3_07 import SALT, WATER, cup, fluid, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-07-lab-two-cups-one-box", size=(FULL, 2.9), kind="apparatus",
        alt="A tray with two plastic cups of equal size side by side, not touching, under one clear plastic box turned upside down. "
            "One cup has water. The other has salt water and a little solid salt at the bottom. Each cup and the box have a label "
            "that says lab, do not drink.")
def setup(c):
    page(c, FULL, 2.9)
    c.path([(0.7, 1.35), (1.0, 1.0), (12.4, 1.0), (12.7, 1.35)], width=1.6)
    c.path([(2.4, 1.08), (2.4, 5.9), (11.0, 5.9), (11.0, 1.08)], width=1.5, color="#5B7C99")
    c.path([(2.15, 1.08), (2.4, 1.08)], width=1.5, color="#5B7C99")
    c.path([(11.0, 1.08), (11.25, 1.08)], width=1.5, color="#5B7C99")
    for x, salt in ((4.5, False), (8.9, True)):
        fluid(c, x - 1.1, 1.12, x + 1.1, 2.35, WATER if not salt else "#5E8FA8")
        if salt:
            for k in range(13):
                c.circle((x - 1.0 + 0.165 * k, 1.2 + 0.05 * (k % 3)), 0.06, color=SALT, width=0.4, fill="white")
        cup(c, x - 1.1, 1.12, x + 1.1, 3.6, slope=0.0)
        c.rounded_rect(x - 0.95, 2.55, x + 0.95, 3.4, 0.05, width=0.6, fill="white")
        words(c, (x, 3.17), "lab,", size="scriptsize")
        words(c, (x, 2.8), "do not drink", size="scriptsize")
        words(c, (x, 4.05), "water and salt" if salt else "water")
    c.rounded_rect(5.75, 4.85, 7.65, 5.7, 0.05, width=0.6, fill="white")
    words(c, (6.7, 5.47), "lab,", size="scriptsize")
    words(c, (6.7, 5.1), "do not drink", size="scriptsize")
    words(c, (6.7, 6.4), "clear box, upside down, over both")
    words(c, (6.7, 0.5), "tray")
