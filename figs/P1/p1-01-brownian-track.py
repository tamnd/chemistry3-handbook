"""P1, Chapter 1, fig:ato-brownian-track. Perrin's drawing of the tracks of three grains, photos/perrin-tracks."""

from chb.figlib import WIDE, figure, photo


@figure("p1-01-brownian-track", size=(WIDE, 3.4), kind="photograph",
        alt="A printed grid of small squares with three zigzag tracks. Each track is a chain of short straight lines "
            "between dots. The lines turn at every dot, cross each other and drift with no plan.")
def brownian_track(c):
    photo.show(c, photo.read("photos/perrin-tracks"), width=9.6, bar=False, credit=False)
