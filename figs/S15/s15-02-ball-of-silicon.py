"""S15, Chapter 2, fig:doz-ball-of-silicon. A photograph of a polished ball of silicon-28."""

from _s15 import page

from chb.figlib import figure, photo

SIZE = (3.4, 3.4)


@figure("s15-02-ball-of-silicon", size=SIZE, kind="photograph",
        alt="A photograph of a hand that holds a polished ball of silicon, about as wide as the palm. The laboratory around it is mirrored in it, bent like in a Christmas ball.")
def ball(c):
    page(c, *SIZE)
    photo.show(c, photo.read("photos/silicon-sphere"), width=8.4, at=(0.12, 8.52), credit=False)
