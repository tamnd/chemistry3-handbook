"""M3, Chapter 11, Section 11.5. The energy of a powder while borders replace its surface, and then while its grains grow."""

# names
from _m3 import CERAMIC, METAL, block, curve, line, mark, page, plot, says, words

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("m3-11-surface-goes-borders-come", size=(FULL, H), kind="graph",
        alt="Left, a graph with the share of the surface that has gone, from 0 to 1: the energy of the surface falls from 1533 to 0 joules, that of the borders climbs from 0 to 383 joules, and the sum falls all the way. Right, bars of the energy of the borders for grains of 0.1, 0.2, 0.5 and 1 micrometre: 383, 192, 77 and 38 joules.")
def draw(c):
    page(c, FULL, H)
    SURFACE, BORDERS = 1533.0, 383.25                          # J for one mole of alumina in grains of 0.1 um: 1533 m2 at 1 J/m2, half as much area at 0.5 J/m2
    at = plot(c, (1.5, 1.75, 7.0, 6.1), (0, 1), (0, 1600), (0, 0.25, 0.5, 0.75, 1), (0, 400, 800, 1200, 1600), "share of the surface that has gone", "energy of one mole, J", grid=True)
    curve(c, at, lambda x: SURFACE * (1 - x), 0, 1, colour=METAL, dash="dashed", n=2)
    curve(c, at, lambda x: BORDERS * x, 0, 1, colour=CERAMIC, dash="dashed", n=2)
    line(c, at, [(0, SURFACE), (1, BORDERS)], colour="ink", width=2.0)
    mark(c, *at(0, SURFACE))
    mark(c, *at(1, BORDERS))
    words(c, *at(0.57, 1080), "sum", pos="right")
    words(c, *at(0.27, 640), "surface", colour=METAL)
    words(c, *at(0.6, 95), "borders", colour=CERAMIC, pos="right")
    at = plot(c, (9.0, 1.75, 13.0, 6.1), (0, 4), (0, 500), (), (0, 100, 200, 300, 400, 500), "size of the grains, µm", "energy of the borders, J", grid=True)
    for k, d in enumerate((0.1, 0.2, 0.5, 1.0)):
        e = BORDERS * 0.1 / d
        block(c, at, k + 0.2, k + 0.8, e, CERAMIC)
        x, y = at(k + 0.5, e)
        words(c, x, y + 0.27, f"{e:.0f}")
        words(c, x, 1.42, f"{d:g}")
    says(c, 13.35, 0.3, "computed with chosen energies of surface and border")
