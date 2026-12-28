"""P5, Chapter 14, fig:unk-two-gases. A piece of a record with two kinds of pairs."""

from _p5_14 import FULL, figure, page, say, says, strip

H = 1.9


@figure("p5-14-two-gases-in-one-bottle", size=(FULL, H), kind="graph",
        alt="A strip from 2648 to 2712 with ten or so gaps. Some gaps are narrow pairs of equal depth, less than half a unit apart. Others are pairs of a deep and a shallow gap about 1.8 apart.")
def draw(c):
    page(c, FULL, H)
    strip(c, "hbr-hcl", 1.35, 2.8, 2648, 2712, range(2650, 2711, 10), "", x0=0.4)
    say(c, 0.1, 0.35, "wavenumber, cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.35, "measured")
