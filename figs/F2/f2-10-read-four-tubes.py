"""F2, Chapter 10, fig:mel-four-tubes. For the check question of Section 10.1: four tubes in one block at 121 °C."""

from _f2_10 import tube

from chb.figlib import figure

SHOWS = {"A": "dry", "B": "wet", "C": "clear", "D": "last crystal"}


@figure("f2-10-read-four-tubes", size=(4.2, 2.1), kind="drawing",
        alt="Four thin tubes, A to D, at the same temperature. A holds a dry powder, B a powder with drops at the wall, C a clear liquid, and D a clear liquid with one crystal in "
            "it.")
def four_tubes(c):
    c.view(-1.6, 9.4, -1.5, 5.0)
    for i, (name, what) in enumerate(SHOWS.items()):
        tube(c, 2.6 * i, 0, what, seed=30 + i, long=4.6)
        c.text((2.6 * i, -0.95), name, gap=0)
