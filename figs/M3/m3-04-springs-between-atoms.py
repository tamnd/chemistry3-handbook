"""M3, Chapter 4, section 1. A row of atoms before and during a pull."""

# names
from _m3 import GREY, METAL, PULL, arrow, page, says, words
from _m3_04 import kind

from chb.figlib import FULL, MARK, figure, tint
# end

H = 1.9


def spring(c, x0, x1, y, colour, n=5, r=0.13):
    """A zigzag between two atoms."""
    a, b = x0 + 0.1 * (x1 - x0), x1 - 0.1 * (x1 - x0)
    pts = [(x0, y), (a, y)] + [(a + (b - a) * (k + 0.5) / (2 * n), y + r * (-1) ** k) for k in range(2 * n)] + [(b, y), (x1, y)]
    c.path(pts, color=colour, width=1.1)


@figure("m3-04-springs-between-atoms", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two rows of eight atoms with a spring in each gap. In the upper row nothing pulls, and a gap is r-nought wide. In the lower row two arrows pull at the ends, and each of the seven gaps is wider by the same small way x, so the last atom has moved seven times as far.")
def rows(c):
    page(c, FULL, H)
    d, x0 = 1.35, 1.6
    for y, gap, colour in ((3.65, d, GREY), (1.85, d + 0.14, PULL)):
        for k in range(8):
            if k < 7:
                spring(c, x0 + gap * k + 0.24, x0 + gap * (k + 1) - 0.24, y, colour)
            c.circle((x0 + gap * k, y), 0.24, fill=tint(METAL, 0.45), color=METAL, width=1.0, layer=MARK)
    c.segment((x0, 4.1), (x0, 4.4), color="mutedtext", width=0.8)
    c.segment((x0 + d, 4.1), (x0 + d, 4.4), color="mutedtext", width=0.8)
    words(c, x0 + d / 2, 4.3, "$r_0$")
    g = d + 0.14
    for x in (x0, x0 + g):
        c.segment((x, 1.4), (x, 1.1), color="mutedtext", width=0.8)
    words(c, x0 + g / 2, 1.2, "$r_0 + x$")
    end = x0 + 7 * d
    c.segment((end, 3.35), (end, 1.05), color="mutedtext", width=0.8, dash="dashed")
    c.segment((x0 + 7 * g, 1.5), (x0 + 7 * g, 1.05), color="mutedtext", width=0.8, dash="dashed")
    words(c, (end + x0 + 7 * g) / 2, 0.82, "$7x$")
    arrow(c, x0 - 0.3, 1.85, x0 - 1.1, 1.85)
    arrow(c, x0 + 7 * g + 0.3, 1.85, x0 + 7 * g + 1.0, 1.85)
    says(c, 13.35, 0.3, "model")
