"""B3, Chapter 5, fig:dmg-cut-out. Five invented pairs, with U opposite G."""

from _b3 import GREY, RIGHT, page
from _b3_01 import panel
from _b3_05 import HOT, PAIR, comb, number, sugar_ring, words
from _b3_strand import base, phosphate
from chb.figlib import FULL, figure


@figure("b3-05-cut-out-and-filled-in", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="Four pictures of five pairs. In 1 the letter U has left its sugar in the upper strand. In 2 the strand is cut on the 5 prime side of the empty sugar. In 3 the new letter C stands in the gap and the empty sugar with its phosphate is outside. In 4 the strand is whole again.")
def cut_out_and_filled_in(c):
    page(c, FULL, 3.5)
    top = "GAUCT"
    low = "CTGGA"
    names = ("off: the bond to the sugar breaks", "cut: the strand opens before it", "fill: C comes, the empty sugar goes", "close: the seam is joined")
    states = (("GA_CT", ()), ("GA_CT", (2,)), ("GACCT", (3,)), ("GACCT", ()))
    if top[2] != "U" or low[2] != "G":
        raise ValueError("the place is U opposite G")
    for j, (row, cut) in enumerate(states):
        x0, y0 = 0.1 + 6.75 * (j % 2), 4.5 - 4.35 * (j // 2)
        panel(c, x0, y0, x0 + 6.55, y0 + 4.2, GREY, 0.97)
        number(c, x0 + 0.4, y0 + 3.8, j + 1)
        words(c, x0 + 0.75, y0 + 3.8, names[j], "right")
        x, y, pitch = x0 + 1.55, y0 + 0.5, 0.86
        xs = comb(c, x, y + PAIR, row, up=False, pitch=pitch, width=0.56, cut=cut)
        comb(c, x, y, low, up=True, five="right", pitch=pitch, width=0.56)
        high = y + PAIR
        if j == 0:
            base(c, x0 + 5.95, high + 0.35, "U", False, 0.5)
            c.path([(xs[2], high - 0.45), (xs[2] + 0.1, high + 0.55), (x0 + 5.5, high + 0.75), (x0 + 5.75, high + 0.4)], color=HOT, width=1.3, arrow="->", smooth=True)
        if j == 1:
            m = (xs[1] + xs[2]) / 2 - 0.07
            c.segment((m, high + 0.35), (m, high - 0.35), color=HOT, width=1.8)
            words(c, m - 0.1, high + 0.5, "OH", colour=HOT)
        if j == 2:
            sugar_ring(c, x0 + 5.75, high + 0.75, (x0 + 5.75, high + 1.2), r=0.17)
            c.segment((x0 + 5.9, high + 0.62), (x0 + 6.2, high + 0.62), color="#475569", width=1.3)
            phosphate(c, x0 + 6.26, high + 0.62, r=0.09)
            c.arrow((xs[2] + 0.2, high + 0.55), (x0 + 5.45, high + 0.7), color=HOT, width=1.3)
            c.rounded_rect(xs[2] - 0.34, high - 0.8, xs[2] + 0.34, high - 0.1, 0.05, color=RIGHT, width=1.8)
        if j == 3:
            m = (xs[2] + xs[3]) / 2
            c.circle((m, high), 0.24, color=RIGHT, width=1.8)
