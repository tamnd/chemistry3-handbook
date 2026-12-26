"""B2, Chapter 4, fig:nad-check-real. The line of a carrier for one electron."""

from _b2_04 import ELECTRON, GREY, TENFOLD, Plot, page, tint
from chb.figlib import FULL, figure

H = 2.8


@figure("b2-04-check-real-potential", size=(FULL, H), kind="graph",
        alt="A straight line on a scale of powers of ten for empty to full, from one in a hundred to a thousand. The potential is plus 0.10 volt at "
            "one and plus 0.223 volt at a hundred. No numbers are written at the line, only a grid.")
def draw(c):
    page(c, FULL, H)
    p = Plot(c, (1.6, 1.15, 12.9, 6.0), (1e-2, 1e3), (0.3, -0.05), logx=True)
    p.axes([10.0 ** k for k in range(-2, 4)], (-0.05, 0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3), "number of empty ones for each full one", r"$E$ in V", fy="{:.2f}", grid=True)
    for k in range(-2, 4):
        p.upright(10.0 ** k, color=tint(GREY, 0.78), width=0.5, dash="solid")
    p.points((1e-2, 1e3), (0.10 - 2 * TENFOLD / 1000, 0.10 + 3 * TENFOLD / 1000), ELECTRON, 1.9)
