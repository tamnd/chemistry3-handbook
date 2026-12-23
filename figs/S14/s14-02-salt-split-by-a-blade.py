"""S14, Chapter 2, fig:giv-salt-split-by-a-blade. A block of rock salt with flat faces at right angles."""

from chb.figlib import WIDE, figure, photo


@figure("s14-02-salt-split-by-a-blade", size=(WIDE, 3.55), kind="photograph",
        alt="A clear, greyish block of rock salt before a black ground. All its faces are flat and meet at right angles, and many small steps with square corners run over it.")
def salt_split_by_a_blade(c):
    photo.show(c, photo.read("photos/halite-wieliczka"), width=9.2)
