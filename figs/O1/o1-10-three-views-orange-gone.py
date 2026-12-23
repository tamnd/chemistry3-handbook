"""O1, Chapter 10, fig:alk-three-views. Bromine and ethene in three views."""

from _o1_10 import ORANGE, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BR, C, HY = "#9A3412", "#374151", "white"


def tube(c, x, y, colour, words):
    c.path([(x - 0.8, y + 3.0), (x - 0.8, y + 0.7), (x - 0.55, y + 0.2), (x, y), (x + 0.55, y + 0.2), (x + 0.8, y + 0.7), (x + 0.8, y + 3.0)], width=0.9)
    c.path([(x - 0.74, y + 2.1), (x - 0.74, y + 0.7), (x - 0.5, y + 0.25), (x, y + 0.07), (x + 0.5, y + 0.25), (x + 0.74, y + 0.7), (x + 0.74, y + 2.1)],
           color="muted", width=0.4, closed=True, fill=colour)
    c.text((x, y - 0.75), words)


def ethene(c, x, y):
    for dx in (-0.95, 0.95):
        for dy in (-0.55, 0.55):
            c.circle((x + dx, y + dy), 0.3, fill=HY, color="ink", width=0.6)
    for dx in (-0.45, 0.45):
        c.circle((x + dx, y), 0.48, fill=C, color="ink", width=0.6)


def bromine(c, x, y):
    for dx in (-0.5, 0.5):
        c.circle((x + dx, y), 0.55, fill=BR, color="ink", width=0.6)


def product(c, x, y):
    for dx, dy in ((-1.0, -0.45), (-0.55, -0.7), (1.0, 0.45), (0.55, 0.7)):
        c.circle((x + dx, y + dy), 0.3, fill=HY, color="ink", width=0.6)
    for dx in (-0.45, 0.45):
        c.circle((x + dx, y), 0.48, fill=C, color="ink", width=0.6)
    for s in (-1, 1):
        c.circle((x + 0.5 * s, y - 0.9 * s), 0.55, fill=BR, color="ink", width=0.6)


@figure("o1-10-three-views-orange-gone", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of one test. What you see: a tube with an orange liquid, an arrow, and the same tube with a clear liquid. What the "
            "particles do: above, two molecules of ethene and two of bromine; below, two larger molecules, each with two carbon atoms, "
            "four hydrogen atoms and two bromine atoms. What the symbols say: C2H4 plus Br2 gives C2H4Br2.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    ch.conserved({"C2H4": 1, "Br2": 1}, {"C2H4Br2": 1})
    tube(see, 2.4, 4.2, ORANGE, "before")
    see.path([(4.0, 5.6), (6.0, 5.6)], width=0.9, arrow="->")
    tube(see, 7.6, 4.2, "#F3F8FA", "after")
    see.text((5.0, 1.6), "bromine meets an alkene")
    do.segment((0.3, 5.0), (9.7, 5.0), color="muted", width=0.6)
    for x, y in ((2.6, 8.5), (7.2, 6.5)):
        ethene(do, x, y)
    for x, y in ((7.0, 8.7), (2.6, 6.2)):
        bromine(do, x, y)
    for x, y in ((2.8, 2.5), (7.2, 2.5)):
        product(do, x, y)
    symbols.label((5, 8.1), r"\mathrm{CH_2{=}CH_2}", pos="center")
    symbols.label((5, 6.9), r"+\;\mathrm{Br_2}", pos="center")
    symbols.path([(5, 5.9), (5, 4.4)], width=0.9, arrow="->")
    symbols.label((5, 3.4), r"\mathrm{CH_2Br{-}CH_2Br}", pos="center")
    symbols.text((5, 1.6), "nothing is left over")
