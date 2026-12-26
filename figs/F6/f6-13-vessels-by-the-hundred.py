"""F6, Chapter 13, fig:nmt-vessels. The pottery vessel for the mould, a drawing from the papers of Norman Heatley."""

from _f6_13 import figure

from chb.figlib import photo

VESSEL = photo.read("photos/penicillin-vessel-heatley")
WIDTH = 4.2


@figure("f6-13-vessels-by-the-hundred", size=(WIDTH, 3.1), aspect="auto", kind="photograph",
        alt="An old drawing in ink. Left five flat vessels stand side by side like books, each with a short spout that is closed with wool. Right one vessel lies flat, with its measures: 22 wide, 27.5 long, 6 high, the spout 3.7 centimetres "
            "inside.")
def vessel(c):
    photo.show(c, VESSEL, width=2.5 * WIDTH, bar=False, credit=False)
