"""F2, Chapter 3, fig:eha-glove-and-drop. A drop on a gloved hand at the start and a quarter of a minute later: the two pictures are the same."""

from _f2_03 import clock, drop, open_hand

from chb.figlib import FULL, figure


@figure("f2-03-glove-and-drop", size=(FULL, 2.3), kind="drawing",
        alt="Two pictures of the same hand in a thin blue glove, with a drop on its back. A clock beside the first shows 0 seconds, and a clock beside the "
            "second shows 15 seconds. Nothing else is different.")
def glove_and_drop(c):
    c.view(0, 13.4, 0, 5.8)
    for x, share, words in ((0.0, 0.0, "0 seconds"), (6.9, 0.25, "15 seconds")):
        c.rounded_rect(x + 0.05, 0.1, x + 6.45, 5.7, 0.15, fill="white", color="light", width=0.9)
        open_hand(c, (x + 2.5, 1.9), size=2.0, arm=0.85)
        drop(c, (x + 2.55, 2.9), 0.16)
        clock(c, (x + 5.1, 3.3), 0.75, share, words)
