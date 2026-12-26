"""B1, Chapter 10, fig:swe-coil-band. Eight units with alpha links as a coil, and eight with beta links as a band. The moving figure is interactive/coil-and-band."""

from _b1 import page
from _b1_10 import (
    ALPHA,
    BETA,
    GREY,
    SHEET,
    chain_in_space,
    heading,
    ruler,
    say,
    sticks,
    view,
)
from chb.figlib import FULL, figure

H, S = 3.0, 0.185                                         # S: cm for each Å, 18.5 million times larger


@figure("b1-10-coil-and-band", size=(FULL, H), kind="molecule-3d",
        alt="Two chains of eight glucose units as sticks at one scale. On the left the coil with alpha links, once from the side, where it is short and climbs by a little more than one turn, and once from the end, where the units stand in a circle round an empty middle. On the right the band with beta links, a straight line of rings nearly three times as long, and from the end a thin flat shape. The oxygen atoms of the links are brown in the coil and blue in the band.")
def f(c):
    page(c, FULL, H)
    coil, band = chain_in_space("alpha", 8), chain_in_space("beta", 8)
    sticks(c, coil, view(S, (2.2, 5.0), 90), r=0.06, width=1.1, link=ALPHA)
    sticks(c, coil, view(S, (2.2, 1.45), 90, end=True), r=0.06, width=1.1, link=ALPHA)
    sticks(c, band, view(S, (8.95, 5.0), SHEET[0]), r=0.06, width=1.1, link=BETA)
    sticks(c, band, view(S, (6.0, 1.45), SHEET[0], end=True), r=0.06, width=1.1, link=BETA)
    heading(c, 2.2, 7.25, r"$\alpha$ links: a coil", ALPHA)
    heading(c, 8.95, 7.25, r"$\beta$ links: a band", BETA)
    say(c, 4.05, 3.0, "from the end", GREY)
    ruler(c, 10.4, 1.5, S, 10, "1 nm")
    say(c, 11.3, 0.7, "18.5 million times larger", GREY)
