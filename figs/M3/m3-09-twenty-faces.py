"""M3, Chapter 9, fig:lum-twenty. What passes a stack of faces of paper fibre, with air, water or oil between the fibres."""

from _m3_09 import BLUE, FIBRE, OIL, STEEL, WATER, arrow, curve, face, page, plot, says, stack, words

from chb.figlib import FULL, figure

H = 2.95


@figure("m3-09-twenty-faces", size=(FULL, H), aspect="auto", kind="graph",
        alt="The share of light that passes a stack of faces, in percent, against the number of faces from 0 to 60. With air between the fibres the curve falls fast and reaches 50 percent at "
            "twenty faces. With water it falls slowly to 89 percent, and with oil it stays near 98. Two arrows mark the values for air and oil at twenty faces.")
def twenty(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.25, 11.2, 6.3), (0, 60), (0, 100), (0, 10, 20, 30, 40, 50, 60), (0, 20, 40, 60, 80, 100), "number of faces", "light that passes, in percent", grid=True)
    for name, m, ink, dy in (("air", 1, STEEL, 0), ("water", WATER, BLUE, 0), ("oil", OIL, "#A16207", 0.05)):
        r = face(FIBRE, m)
        curve(c, at, lambda n, r=r: 100 * stack(n, r), 0, 60, colour=ink, width=2.0)
        words(c, 11.35, at(60, 100 * stack(60, r))[1] + dy, name, pos="right", gap=0)
    for m, word, dx in ((1, r"air: 50 \%", 0), (OIL, r"oil: 98 \%", 0)):
        x, y = at(20, 100 * stack(20, face(FIBRE, m)))
        arrow(c, x, y - 1.15, x, y - 0.1, colour="ink", width=1.4)
        words(c, x + 0.15, y - 0.95, word, pos="right", gap=0)
    says(c, 13.3, 0.25, "model", pos="left")
