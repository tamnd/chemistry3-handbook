"""E2, Chapter 10: a photograph of cinnabar, the red ore of mercury."""

from _e2_10 import FULL, figure
from chb.figlib import photo

COLOURS = "real"


@figure("e2-10-opening-red-stone", size=(FULL, 3.5), kind="photograph",
        alt="A photograph of a stone: many dark red crystals with flat, shining faces sit in a crust of white and yellowish crystals. The ground is dark.")
def stone(c):
    photo.show(c, photo.read("photos/cinnabar-on-dolomite"), width=13.2, credit=False)
