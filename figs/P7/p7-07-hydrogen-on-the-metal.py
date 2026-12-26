"""P7, Chapter 7, fig:btv-hydrogen-on-the-metal. Three levels on the way from the ion to the gas, for three metals."""

from _p7 import OXIDIZED, REDUCED, STRUT, page

from chb.figlib import FULL, figure

METALS = (("holds H too weakly", 1.25), ("between", 0.0), ("holds H too strongly", -1.25))        # height of the middle level, invented


@figure("p7-07-hydrogen-on-the-metal", size=(FULL, 2.8), kind="energy-profile",
        alt="Three pictures with three levels each: hydrogen ions, H on the metal, hydrogen gas. The first and the last level are at one height in all "
            "three. When the metal holds H too weakly, the middle level is high and the first step climbs. In between all three are level. When it "
            "holds H too strongly, the middle level is low and the second step climbs.")
def levels(c):
    page(c, FULL, 2.8)
    zero = 3.5
    c.arrow((0.35, 1.3), (0.35, 5.6), width=0.8)
    c.text((0.2, 6.0), STRUT + "energy, invented heights", pos="right", gap=0)
    for k, (name, h) in enumerate(METALS):
        x0 = 0.75 + 4.25 * k
        c.segment((x0, zero), (x0 + 3.9, zero), dash="dotted", width=0.6)
        spots = ((x0 + 0.1, zero, OXIDIZED), (x0 + 1.5, zero + h, "ink"), (x0 + 2.9, zero, REDUCED))
        for (xa, ya, _), (xb, yb, _) in zip(spots, spots[1:], strict=False):
            c.segment((xa + 0.9, ya), (xb, yb), dash="dashed", width=0.8)
        for x, y, colour in spots:
            c.segment((x, y), (x + 0.9, y), color=colour, width=2.8)
        low = 2.9 if h >= 0 else 3.85
        c.text((x0 + 0.55, low), STRUT + r"$\mathrm{H}^{+}$", pos="center", color=OXIDIZED)
        c.text((x0 + 3.35, low), STRUT + r"$\mathrm{H}_2$", pos="center", color=REDUCED)
        c.text((x0 + 1.95, zero + h + (0.4 if h >= 0 else -0.4)), STRUT + "H", pos="center")
        if h:
            x = x0 + (1.25 if h > 0 else 2.65)
            c.arrow((x, zero + min(h, 0)), (x, zero + max(h, 0)), width=1.2)
            c.text((x0 + 1.95, 0.95), STRUT + ("the first step climbs" if h > 0 else "the second step climbs"), pos="center")
        else:
            c.text((x0 + 1.95, 0.95), STRUT + "no step climbs far", pos="center")
        c.text((x0 + 1.95, 0.4), STRUT + r"\textbf{" + name + "}", pos="center")
