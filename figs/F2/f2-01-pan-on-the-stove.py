"""F2, Chapter 1, fig:rsk-pan-on-the-stove. The kitchen of the opening, with no word in it."""

from _f2_01 import kitchen

from chb.figlib import FULL, figure


@figure("f2-01-pan-on-the-stove", size=(FULL, 2.8), kind="drawing",
        alt="A kitchen from the side. On the left a small child stretches a hand to the handle of a pan, which sticks out over the edge of a "
            "cooker. The flame is on and there is oil in the pan. A towel hangs on a rail close to the pan. A glass of water with a spoon in it and an open "
            "bottle of oil stand on the counter. On the right an adult stands outside the open door, and a school bag lies on the floor in front of the door.")
def pan_on_the_stove(c):
    c.view(0, 13.4, 0, 7.05)
    kitchen(c)
