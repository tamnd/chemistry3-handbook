"""P3, Chapter 2, fig:acc-room. Six experiments of 1850: the rise as read, and after the part of the room is taken off."""

from _p3 import GREY, STRUT
from _p3_01 import rows
from _p3_02 import HOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SIX = rows("data/P3/joule-1850/extract/water.csv")[:6]
RAW = [q["end_F"] - q["start_F"] for q in SIX]
ROOM = [0.0464 * (q["air_F"] - (q["start_F"] + q["end_F"]) / 2) - 0.0020 for q in SIX]
NET = [a - b for a, b in zip(RAW, ROOM, strict=True)]
assert [round(v, 3) for v in RAW] == [0.656, 0.657, 0.645, 0.599, 0.575, 0.562]
assert [round(v, 3) for v in NET] == [0.554, 0.572, 0.573, 0.550, 0.557, 0.571]


@figure("p3-02-room-and-rise", size=(FULL, 2.3), kind="graph", aspect="auto",
        alt="Six experiments, each with two points. The rise as read falls from 0.656 to 0.562 degrees Fahrenheit. After the part of the room is taken off, the points lie between 0.550 and 0.573 without a direction. "
            "The arrow between the two points is long in the first experiment and nearly nothing in the sixth.")
def room(c):
    ph.plot_frame(c, 0, 8.4, 0.52, 0.68, x=r"\mathrm{experiment}", y=r"\mathrm{rise}", yunit=r"{}^{\circ}F", xticks=(1, 2, 3, 4, 5, 6), yticks=(0.52, 0.56, 0.60, 0.64),
                  yticklabels=("0.52", "0.56", "0.60", "0.64"))
    for k, (a, b) in enumerate(zip(RAW, NET, strict=True), 1):
        if a - b > 0.03:
            c.arrow((k, a - 0.004), (k, b + 0.005), color=GREY, width=1.0)
    c.points(list(enumerate(RAW, 1)), color=GREY, r=3.0)
    c.points(list(enumerate(NET, 1)), color=HOT, r=3.0)
    c.text((3.25, 0.648), STRUT + "as read, with the help of the warm room", pos="right", gap=0, color="mutedtext")
    c.text((6.3, 0.571), STRUT + "without the room", pos="right", gap=0, color=HOT)
