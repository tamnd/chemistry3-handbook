"""F1, Chapter 9, fig:eig-two-tones. Carbon dioxide has two equal bonds, and the tables give two stretching wavenumbers."""

from _f1_09 import ANTI, KEEP, OTHER, SYM, co2

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"


@figure("f1-09-two-tones", size=(FULL, 2.4), kind="drawing",
        alt="A carbon dioxide molecule as three balls in a line with two equal springs, each marked 1.16 angstrom. Below it is an axis of "
            "wavenumbers from 1000 to 2600 per centimetre with two marks for the stretching of the bonds, at 1333 and at 2349.")
def two_tones(c):
    def x(v):
        return (v - 1000) / 1600 * 11
    c.arrow((-0.3, 0), (11.8, 0), width=0.9)
    for v in range(1000, 2601, 200):
        c.tick((x(v), 0))
        c.text((x(v), 0), str(v), pos="below", tick=True, gap=3)
    c.text((11.7, -0.95), "wavenumber (cm⁻¹)", pos="left", gap=0)
    for v, colour, pos in ((SYM, KEEP, "left"), (ANTI, OTHER, "right")):
        c.segment((x(v), 0), (x(v), 0.95), color=colour, width=2.6)
        c.text((x(v), 0.75), f"{v:,}", pos=pos, gap=5, color=colour)
    m = (x(SYM) + x(ANTI)) / 2
    px = co2(c, m, 2.5, (0, 0, 0), gap=1.7, scale=1.15)
    for a, b in zip(px, px[1:], strict=False):
        ph.dimension(c, (a, 2.5), (b, 2.5), offset=-0.62)
        c.text(((a + b) / 2, 1.88), "1.16 Å", pos="below", gap=4)
    c.view(-0.5, 12.0, -1.2, 3.0)
