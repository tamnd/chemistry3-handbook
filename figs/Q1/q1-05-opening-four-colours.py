"""Q1, Chapter 5, fig:hat-opening-four-colours. The photograph of the lines, unchanged, with the name of the photographer below it."""

from _q1 import page

from chb.figlib import FULL, figure, photo


@figure("q1-05-opening-four-colours", size=(FULL, 0.85), kind="photograph",
        alt="A dark strip with thin bright lines. Far on the right stands a strong red line, left of the middle a blue-green one, and further left a violet one and three weaker ones closer and closer together. Between them it is dark.")
def line(c):
    page(c, FULL, 0.85)
    photo.show(c, photo.read("photos/hydrogen-lines"), 2.54 * FULL - 0.1, at=(0.05, 2.13), credit=False)
    c.text((1.27 * FULL, 0.28), "Photograph: Jan Homann, CC BY-SA 3.0", gap=0, size="small", color="mutedtext")
