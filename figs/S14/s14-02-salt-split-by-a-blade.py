"""S14, Chapter 2, fig:giv-salt-split-by-a-blade. A block of rock salt with flat faces at right angles."""

from _s14_02 import STRUT

from chb.figlib import WIDE, figure, photo


@figure("s14-02-salt-split-by-a-blade", size=(WIDE, 3.55), kind="photograph",
        alt="A clear, greyish block of rock salt before a black ground. All its faces are flat and meet at right angles, and many small steps with square corners run over it. One flat face and one row of steps have a label.")
def salt_split_by_a_blade(c):
    photo.show(c, photo.read("photos/halite-wieliczka"), width=9.2)
    for y, words, start, tip in ((-0.55, "a flat face", 1.75, (2.75, -1.45)), (-2.35, "steps", 1.1, (3.2, -3.35))):
        c.text((0.2, y), STRUT + words, pos="right", color="white", gap=0)
        c.arrow((start, y - 0.05), tip, color="white", width=1.4)
