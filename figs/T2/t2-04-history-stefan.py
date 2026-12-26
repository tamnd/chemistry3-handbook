"""T2, Chapter 4, fig:mfx-history-stefan. A narrow tube with a liquid at the bottom and a gas that blows over its mouth, and somebody who reads the level."""

from _t2 import BACK, GREY, MAIN, MOLECULES, WATER, flux, page, words
from _t2_04 import ROOM, person, rect

from chb.figlib import FULL, figure


@figure("t2-04-history-stefan", size=(FULL, 3.0), kind="story",
        alt="A narrow vertical tube with a little liquid at its bottom. A gas flows through a wide pipe over the mouth of the tube. "
            "A ruler stands beside the tube. A person with a notebook reads the level.")
def views(c):
    page(c, FULL, 3.0)
    rect(c, 2.0, 5.6, 9.2, 6.7, colour=GREY, fill=ROOM, k=0.92, width=1.0, layer=BACK)
    rect(c, 5.42, 5.5, 5.98, 5.7, colour=None, fill=ROOM, k=0.92, width=0, layer=MAIN)
    for x in (2.4, 4.6, 6.8):
        c.arrow((x, 6.15), (x + 1.7, 6.15), color=ROOM, width=1.6)
    words(c, 5.6, 7.1, "a gas that takes the vapour away", colour=ROOM)
    rect(c, 5.4, 0.9, 6.0, 2.0, colour=None, fill=WATER, k=0.4, width=0, layer=BACK)
    c.path([(5.4, 5.6), (5.4, 0.9), (6.0, 0.9), (6.0, 5.6)], color="ink", width=1.3)
    flux(c, (5.7, 2.2), (5.7, 5.3), "molecules", width=1.3)
    rect(c, 6.45, 0.9, 6.85, 5.4, colour="#8A6D3B", fill="#E3C878", k=0.3, width=0.8)
    for k in range(1, 18):
        c.segment((6.45, 0.9 + 0.25 * k), (6.45 + (0.24 if k % 2 == 0 else 0.14), 0.9 + 0.25 * k), color="ink", width=0.5)
    words(c, 5.2, 3.8, "the vapour walks", pos="left", colour=MOLECULES)
    words(c, 5.2, 1.5, "a liquid", pos="left", colour=WATER)
    person(c, 9.0, 0.7, 3.2, colour="ink")
    rect(c, 9.55, 2.1, 10.15, 2.75, colour="ink", fill="#FFFFFF", k=0, width=0.9)
    for k in range(3):
        c.segment((9.65, 2.28 + 0.15 * k), (10.05, 2.28 + 0.15 * k), color=GREY, width=0.6)
    c.segment((7.1, 2.0), (8.55, 3.4), color=GREY, width=0.7, dash="dashed")
    words(c, 10.6, 2.6, ["How far has", "the level sunk", "since yesterday?"], pos="right")
    words(c, 13.2, 0.4, "Vienna, 1874", pos="left", colour="mutedtext")
    c.segment((0.6, 0.65), (12.9, 0.65), color=GREY, width=0.8)
