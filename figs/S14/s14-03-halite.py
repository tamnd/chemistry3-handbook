"""S14, Chapter 3, fig:brg-halite. Rock salt from Wieliczka: cubes that grew into one another."""

from chb.figlib import figure, photo


@figure("s14-03-halite", size=(4.1, 3.6), kind="photograph",
        alt="A clear, greyish piece of rock salt before a black ground. It is made of many cubes that have grown into one another. All faces are flat, and all edges meet at right angles.")
def halite(c):
    photo.show(c, photo.read("photos/halite-wieliczka"), width=9.4)
