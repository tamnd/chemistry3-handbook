"""O2, Chapter 3, fig:imi-onion. Two photographs: sliced onions, and fried onions."""

from _o2_03 import FULL, page

from chb.figlib import figure, photo

H, W = 2.0, 6.6


@figure("o2-03-onion-goes-brown", size=(FULL, H), aspect="auto", kind="photograph",
        alt="Left: a metal bowl with pieces of red onion that are white inside, over pieces of tomato. Right: a white plate with small pieces of fried "
            "onion, golden and brown.")
def onion(c):
    page(c, FULL, H)
    photo.show(c, photo.read("photos/onions-sliced"), W, at=(0.03, 5.02), credit=False)
    photo.show(c, photo.read("photos/onions-fried"), W, at=(13.43 - W, 5.02), credit=False)
