"""A2, Chapter 6, fig:cnm-opening. The carbon lines of two substances C10H12O, seven each, from the two measured lists of
data/A2/chemotion-cases. The lists have no heights, so all lines are drawn alike."""

from _a2 import page
from _a2_06 import AXIS, FILE1, FILE2, even, tags, words

from chb.figlib import FULL, figure

H = 3.05


@figure("a2-06-opening-two-flasks", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two carbon spectra one above the other, each with seven lines of one height. File 1: 193.1, 143.9, 141.6, 130.6, 130.1, 21.6 and 20.6 ppm. "
            "File 2: 192.1, 156.4, 134.7, 130.1, 127.3, 34.6 and 23.8 ppm.")
def opening(c):
    page(c, FULL, H)
    for name, shifts, y in (("File 1", FILE1, 4.8), ("File 2", FILE2, 1.15)):
        s = even(c, (0.4, 13.06, y, y + 1.6), shifts, 0.8, axis=AXIS if y < 2 else "", mark=False)
        tags(s, shifts, 0.8, [f"{v:.1f}" for v in shifts], up=0.65)
        words(c, 0.4, y + 2.55, rf"\textbf{{{name}}}\quad C$_{{10}}$H$_{{12}}$O, seven lines", pos="right", gap=0)
