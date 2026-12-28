from _p8_03 import page

from chb.figlib import WIDE, figure, photo

COLOURS = "real"


@figure("p8-03-opening-lotus", size=(WIDE, 3.35), kind="photograph",
        alt="Photograph from above. A pool of water lies in the middle of a round green lotus leaf with straight veins. Round the pool, "
            "under the water, the leaf shines like silver.")
def opening(c):
    page(c, WIDE, 3.35)
    photo.show(c, photo.read("photos/lotus-leaf-with-water"), 10.6, (0.1, 8.45))
