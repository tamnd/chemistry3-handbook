"""S14, Chapter 8, fig:met-bronze-knives. Two copies of knives of the Bronze Age."""

from chb.figlib import FULL, figure, photo


@figure("s14-08-bronze-knives", size=(FULL, 1.75), kind="photograph",
        alt="Two knives of golden brown bronze lie one above the other. Each has a slim handle and a blade that is bent a little, and the edges are bright.")
def bronze_knives(c):
    photo.show(c, photo.read("photos/bronze-knives-cast"), width=13.4)
