"""P3, Chapter 2, fig:acc-wall. One molecule and a piston that comes closer, stands still or goes away with 1 m/s."""

from _p3 import GREY, HEAT, STRUT, WORK, page, tint
from _p3_02 import COOL, STEEL

from chb.figlib import FULL, figure

W, H = FULL, 2.1


@figure("p3-02-wall-that-comes-closer", size=(W, H), kind="drawing",
        alt="Three pictures of a molecule that flies with 500 metres per second to a piston. The piston comes closer with 1 metre per second: the molecule leaves with 502. The piston stands still: it leaves with 500. The piston goes away "
            "with 1 metre per second: it leaves with 498.")
def wall(c):
    page(c, W, H)
    for k, (words, u, out, colour) in enumerate((("the piston comes closer", -1, 502, HEAT), ("the piston stands still", 0, 500, GREY), ("the piston goes away", 1, 498, COOL))):
        x = 0.35 + 4.45 * k
        assert out == 500 - 2 * u
        c.segment((x, 0.85), (x + 3.9, 0.85), color="ink", width=1.4)
        c.segment((x, 3.75), (x + 3.9, 3.75), color="ink", width=1.4)
        c.polygon([(x + 2.95, 0.9), (x + 3.3, 0.9), (x + 3.3, 3.7), (x + 2.95, 3.7)], fill=tint(STEEL, 0.4), color=STEEL, width=0.9)
        c.arrow((x + 0.35, 3.0), (x + 2.88, 2.55), color=GREY, width=1.4)
        c.arrow((x + 2.88, 2.35), (x + 0.35, 1.55), color=colour, width=2.0)
        c.circle((x + 0.3, 3.02), 0.13, color=GREY, width=0.8, fill=tint(GREY, 0.4))
        c.text((x + 1.35, 3.25), STRUT + "500 m/s")
        c.text((x + 1.6, 1.4), STRUT + f"{out} m/s", color=colour)
        if u:
            a, b = (x + 4.0, x + 3.4) if u < 0 else (x + 3.4, x + 4.0)
            c.arrow((a, 2.3), (b, 2.3), color=WORK, width=1.6)
        c.text((x + 1.95, 4.4), STRUT + words, color=colour if u else "ink")
        c.text((x + 1.95, 0.4), STRUT + ("1 m/s" if u else "0 m/s"), color="mutedtext")
