"""O1, Chapter 10, fig:alk-bridge-turn. The bridged ion and the bromide ion from three sides: the still picture of the moving figure."""

from _o1_10 import GREY, bridge, page, together, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o1-10-bridge-turn", size=(FULL, H), kind="molecule-3d",
        alt="Three ball models of the same ion with a bromide ion. From the side: bromine sits above the middle of the two carbon atoms, and the bromide ion comes "
            "from below. From the front, along the bond: one carbon atom hides the other, with bromine above. From above: the large bromine atom "
            "covers the bond between the carbon atoms.")
def turn(c):
    page(c, FULL, H)
    for x, a, b, name in ((2.3, 0, 4, "from the side"), (6.9, 90, 4, "from the front"), (11.2, 0, 86, "from above")):
        together(c, bridge((1.35, -3.0, 0.0)), a, b, 0.95, (x, 3.75))
        words(c, x, 0.25, name, GREY)
