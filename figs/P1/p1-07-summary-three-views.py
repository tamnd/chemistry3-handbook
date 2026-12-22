"""P1, Chapter 7, fig:per-summary. Sulfur in three views: a powder, an atom with three shells, and what the symbols say."""

from _p1_07 import ACC, boxes, fill, hund, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

YELLOW = "#E8CF3A"


@figure("p1-07-summary-three-views", size=(FULL, 2.5), panels=3, kind="three-views",
        alt="Three views of sulfur. What you see: a heap of yellow powder in a dish. What the particles do: one atom with a nucleus of 16 "
            "protons, two electrons close to it, eight farther out and six in the outer cloud. What the symbols say: the configuration, the boxes "
            "of the third shell with two unpaired electrons, and the place in row 3, fourth of the p block.")
def summary_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    held = fill(16)
    shells = [sum(n for k, n in held.items() if k[0] == str(i)) for i in (1, 2, 3)]
    assert shells == [2, 8, 6]
    see.polygon([(1.9, 3.4), (3.3, 4.7), (4.6, 5.9), (5.3, 6.2), (6.1, 5.6), (7.2, 4.5), (8.1, 3.4)], fill=tint(YELLOW, 0.15), color="#8A7A12", width=0.8)
    see.path([(0.8, 4.0), (1.6, 2.6), (8.4, 2.6), (9.2, 4.0)], width=1.4)
    see.segment((1.35, 3.4), (8.65, 3.4), width=0.8)
    see.text((5, 1.5), "sulfur", pos="center")
    for r, light in ((3.9, 0.86), (2.85, 0.66), (1.7, 0.4)):
        do.circle((5, 5.5), r, fill=tint(ACC, light), color=None)
    do.point((5, 5.5), r=2.2)
    for y, n in ((6.45, shells[0]), (7.75, shells[1]), (8.85, shells[2])):
        do.text((5, y), str(n), pos="center")
    do.label((5, 5.5), r"16+", pos="below", gap=4)
    do.text((5, 0.75), "electrons in each shell", pos="center")
    symbols.label((5, 8.6), r"\mathrm{S:\ [Ne]\,3s^2\,3p^4}", pos="center")
    x = boxes(symbols, 1.6, 5.3, hund("3s", held["3s"]), "3s", u=1.5)
    boxes(symbols, x + 0.7, 5.3, hund("3p", held["3p"]), "3p", u=1.5)
    symbols.text((5, 2.7), "row 3", pos="center")
    symbols.text((5, 1.4), "place 4 of the p block", pos="center")
