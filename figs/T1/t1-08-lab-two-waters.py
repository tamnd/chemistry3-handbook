"""T1, Chapter 8, the lab with two waters: the places on the table."""

from _t1 import WATER, page, tint, words
from _t1_02 import jug
from _t1_08 import GREY, HOT, METAL, rect, thermometer

from chb.figlib import FULL, figure

H = 2.35


@figure("t1-08-lab-two-waters", size=(FULL, H), kind="apparatus",
        alt="A table with a towel. On the left the jug A of plastic with cold water and a thermometer in it. In the middle the jug B with warm water of 50 degrees Celsius at most. An arrow goes from B to A. On the right, on a dry place, a pocket scale, and a spoon.")
def way(c):
    page(c, FULL, H)
    rect(c, 0.3, 0.35, 13.1, 0.7, fill=tint("#8A6D3B", 0.7), width=1.0)
    rect(c, 0.8, 0.7, 8.6, 0.84, fill=tint(GREY, 0.7), width=0.7)
    jug(c, 1.6, 0.86, 2.0, 2.7, level=0.35)
    thermometer(c, 2.35, 1.2, 3.35, 0.35)
    words(c, 2.6, 5.35, ["jug A", "cold water first"])
    jug(c, 5.6, 0.86, 2.0, 2.7, level=0.65, colour=HOT)
    words(c, 6.7, 5.35, ["jug B", "warm water, 50 °C at most"])
    c.path([(5.55, 3.75), (4.95, 4.3), (4.1, 4.3), (3.1, 3.2)], color=HOT, width=1.7, arrow="->")
    words(c, 4.5, 3.7, "slowly", colour=HOT)
    c.path([(9.5, 0.7), (12.3, 0.7), (12.1, 1.15), (9.7, 1.15)], closed=True, width=1.1, fill=tint(METAL, 0.5))
    rect(c, 9.55, 1.15, 12.25, 1.28, fill=tint(METAL, 0.3))
    rect(c, 10.4, 0.78, 11.4, 1.08, fill="white", width=0.8)
    words(c, 10.9, 0.93, "0 g")
    words(c, 10.9, 2.2, ["pocket scale", "on a dry place"])
    c.path([(9.2, 3.25), (11.6, 3.65)], width=2.4, color="#8A6D3B")
    c.path([(11.6, 3.52), (12.2, 3.57), (12.45, 3.75), (12.15, 3.93), (11.55, 3.8)], closed=True, width=1.0, fill=tint("#8A6D3B", 0.5))
    words(c, 10.9, 4.3, "a spoon for stirring")
    assert WATER
