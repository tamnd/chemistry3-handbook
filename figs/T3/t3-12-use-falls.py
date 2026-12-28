"""T3, Chapter 12, fig:gwr-use-falls. The use of six groups of gases in the whole world, 1986 to 2021, from data/T3/ozone-gases. The table has no numbers for 1987 and 1988."""

from _t3 import GREY, MASS, WRONG, page, says, words
from _t3_03 import Paper
from _t3_12 import world

from chb.figlib import FULL, figure


@figure("t3-12-use-falls", size=(FULL, 3.4), kind="graph",
        alt="A graph from 1986 to 2021. All six groups together begin at 1303 thousand tonnes, reach 1658 in 1989 and fall to 263 "
            "in 2000 and 17 in 2021. CFCs alone begin at 1085 and are near zero from 2009 on. Dates are marked: Montreal 1987, "
            "London 1990, Copenhagen 1992.")
def views(c):
    page(c, FULL, 3.4)
    W = world()
    f = Paper(c, (1.5, 12.9), (1.65, 7.4), (1985, 2022), (0, 1800))
    f.bottom([1986, 1990, 1995, 2000, 2005, 2010, 2015, 2020], "year")
    f.left([0, 300, 600, 900, 1200, 1500, 1800], "thousands of tonnes a year, weighted by harm to ozone", grid=True)
    every = {y: sum(d.values()) for y, d in W.items()}
    assert (round(every[1986]), round(every[1989]), round(every[2000]), round(every[2021])) == (1303, 1658, 263, 17) and 1987 not in W and 1988 not in W
    for row, ink, mark in ((every, MASS, "all six groups"), ({y: d["cfc"] for y, d in W.items()}, WRONG, "CFCs")):
        c.path([f.at(y, v) for y, v in row.items() if y > 1988], color=ink, width=2)
        c.path([f.at(1986, row[1986]), f.at(1989, row[1989])], color=ink, width=0.9, dash="dotted")
        c.circle(f.at(1986, row[1986]), 0.07, fill=ink, color=ink)
    words(c, *f.at(1998.3, 450), "all six groups", pos="right", colour=MASS)
    words(c, *f.at(1988.5, 450), "CFCs", colour=WRONG)
    c.segment(f.at(1988.9, 525), f.at(1990.9, 625), color=WRONG, width=0.7)
    for k, (y, t) in enumerate(((1987, "1987: the treaty of Montreal"), (1990, "1990: London, an end is decided"), (1992, "1992: Copenhagen, the end comes in 1996"))):
        v = (1735, 1350, 1050)[k]
        c.segment(f.at(y, 0), f.at(y, v), color=GREY, width=0.8, dash="dashed")
        p = f.at(1996, v)
        words(c, *p, t, pos="right", colour="ink")
        c.segment((p[0] - 0.1, p[1]), f.at(y, v), color=GREY, width=0.6)
    says(c, 13.2, 0.35, "computed from the reports of the states")
