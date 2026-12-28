"""M2, Chapter 8, fig:mse-powers. Conductivities of twelve solids at 20 degrees on a line of powers of ten (wikipediaresistivityphysics2026)."""

from _m2_08 import ANTI, BAND, BOND, FULL, MINUS_SIGN, figure, math, page, say

SOLIDS = (("fused quartz", 1.3e-18, -1.0), ("sulfur", 1e-16, 1.0), ("hard rubber", 1e-14, -1.9), ("diamond", 1e-13, 1.9), ("silicon", 4.35e-4, 1.9), ("germanium", 2.17, 1.0),
          ("graphite, across", 3.3e2, -1.0), ("graphite, along", 2.4e5, 1.9), ("nichrome", 6.7e5, -1.9), ("iron", 1.03e7, -1.0), ("silver", 6.30e7, 1.0))
GLASS = (-15, -11)
assert round(math.log10(6.30e7 / 1.3e-18), 1) == 25.7


@figure("m2-08-twenty-five-powers", size=(FULL, 2.4), kind="graph",
        alt="A line of powers of ten from minus 18 to 8, for the conductivity in siemens per metre. From the left: fused quartz, sulfur, hard rubber, glass, diamond, a wide empty stretch, "
            "silicon, germanium, graphite across and along its sheets, nichrome, iron and silver.")
def powers(c):
    page(c, FULL, 2.4)
    y = 2.75

    def at(v):
        return 0.9 + (v + 18.4) * 0.435

    c.path([(0.5, y), (13.1, y)], color="ink", width=1.0)
    for k in range(-18, 9):
        c.segment((at(k), y - 0.08), (at(k), y + 0.08), color="ink", width=0.7)
        if k % 4 == 0:
            c.segment((at(k), y - 0.15), (at(k), y + 0.15), color="ink", width=1.2)
            say(c, at(k), y - 0.42, f"$10^{{{k}}}$".replace("-", MINUS_SIGN) if k else "1")
    for name, v, h in SOLIDS:
        x = at(math.log10(v))
        ink = BOND if v > 1e4 else BAND if v > 1e-6 else ANTI
        c.segment((x, y), (x, y + h), color=ink, width=1.0)
        c.point((x, y), color=ink, r=2.8)
        say(c, x, y + h + math.copysign(0.22, h), name, color=ink)
    c.segment((at(GLASS[0]), y), (at(GLASS[1]), y), color=ANTI, width=4.0)
    say(c, at(-11) + 0.15, y + 0.4, "glass", pos="right", color=ANTI)
    say(c, 0.4, 5.65, "conductivity at 20 °C in S/m", pos="right")
