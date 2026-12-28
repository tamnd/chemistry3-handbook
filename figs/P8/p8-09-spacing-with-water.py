"""P8, Chapter 9: how far sheets and rods stand apart."""

from _p8_09 import FULL, HEAD, SEAT, bead, curve, figure, mark, math, page, plot, says, tint, words

T, ROD = 3.0, 1.9                            # thickness of a sheet and radius of a rod, nm


def sheets(f):
    return T / f


def rods(f):
    """From middle to middle of rods in a honeycomb that take the share f of the volume."""
    return ROD * math.sqrt(2 * math.pi / (math.sqrt(3) * f))


assert [round(sheets(f), 2) for f in (0.8, 0.5, 0.2)] == [3.75, 6.0, 15.0]
assert abs(math.pi * ROD ** 2 / (math.sqrt(3) / 2 * rods(0.5) ** 2) - 0.5) < 1e-12


@figure("p8-09-spacing-with-water", size=(FULL, 2.75), kind="graph",
        alt="Distance against the share of the volume that the soap takes. For sheets the curve goes from 3.75 nanometres at 80 percent over 6 at 50 "
            "to 15 at 20 percent. For rods it rises more slowly, from about 4 at 80 percent to 8 at 20.")
def spacing(c):
    page(c, FULL, 2.75)
    at = plot(c, (1.0, 1.4, 8.7, 5.9), (0.1, 0.9), (0, 16), (0.2, 0.4, 0.6, 0.8), (0, 5, 10, 15), "share of the volume", "distance $d$, nm", grid=True, tick=lambda v: f"{100 * v:.0f} \\%")
    curve(c, at, sheets, 3 / 16, 0.9, HEAD, 2.2)
    curve(c, at, rods, 0.1, 0.9, SEAT, 2.2, dash="dashed")
    for f in (0.2, 0.5, 0.8):
        mark(c, at(f, sheets(f)), HEAD)
    words(c, at(0.22, 0)[0], at(0.2, 14.4)[1], "sheets", pos="right", colour=HEAD)
    words(c, at(0.13, 0)[0] - 0.15, at(0.2, 6.5)[1], "rods", pos="right", colour=SEAT)
    # the two distances
    for k in range(3):
        y = 5.8 - 0.75 * k
        c.path([(9.8, y), (12.2, y)], color=HEAD, width=9.5)
        c.path([(9.8, y), (12.2, y)], color=tint("#D9A514", 0.35), width=6.0)
    c.path([(12.5, 5.8), (12.5, 5.05)], arrow="<->", width=1.0)
    words(c, 12.7, 5.42, "$d$", pos="right")
    for j in range(3):
        for i in range(3 if j % 2 else 4):
            bead(c, (9.9 + 0.75 * (i + 0.5 * (j % 2)), 1.7 + 0.65 * j), 0.21)
    c.path([(9.9, 1.35), (10.65, 1.35)], arrow="<->", width=1.0)
    words(c, 10.27, 1.05, "$d$")
    says(c, 13.2, 0.25, "computed for sheets of 3.0 nm and rods with a radius of 1.9 nm")
