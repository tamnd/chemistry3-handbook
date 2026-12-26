"""P6, Chapter 14, fig:top-pair-as-area. One view of the moving figure: a ball with 33 dots, one for each open state of turning."""

from _p6_14 import (BACK, ball, cos, ENERGY, FACTOR, FULL, GREY, MANY, MARK, page, pair_mass, pi, place3, radians, rect, sin, SMALL, sqrt,
                    thermal_wavelength, tiles, tint, WAY, words)

from chb.figlib import figure


@figure("p6-14-turning-pair-as-area", size=(FULL, 3.0), kind="molecule-3d",
        alt="A ball with the radius d and 33 dots spread evenly over it, filled on the near side and pale on the far side. A small "
        "atom sits in the middle and one on the surface. Beside it stand the tile with the side Lambda, the area and the number "
        "33.")
def f(c):
    page(c, FULL, 3.0)
    n = round(tiles(0.2, 300))
    assert n == 33
    x, y, r = 3.6, 3.75, 2.75
    c.circle((x, y), r, color=GREY, width=1.1, fill=tint(FACTOR, 0.92), layer=BACK)
    for i in range(n):
        z = 1 - (2 * i + 1) / n
        a = i * pi * (3 - sqrt(5))
        p = (sqrt(1 - z * z) * cos(a), z, sqrt(1 - z * z) * sin(a))
        u, v, w = place3(p, 25, 20)
        near = w > 0
        c.circle((x + r * u, y + r * v), 0.12 if near else 0.08, color=FACTOR if near else tint(FACTOR, 0.5), width=0.8,
                 fill=FACTOR if near else "white", layer=MARK)
    ball(c, x, y, 0.3, color=MANY)
    u, v, w = place3((sin(radians(40)) * 0.8, 0.6, cos(radians(40)) * 0.8), 25, 20)
    c.segment((x, y), (x + r * u, y + r * v), color=ENERGY, width=1.8, layer=MARK)
    ball(c, x + r * u, y + r * v, 0.22, color=WAY)
    words(c, x + 0.5 * r * u - 0.12, y + 0.5 * r * v + 0.3, "$d$", color=ENERGY, pos="left")
    side = thermal_wavelength(pair_mass(1.008, 2.016), 300) * 1e9
    area = 4 * pi * 0.2**2
    assert f"{side:.3f} {area:.3f} {area / side**2:.1f}" == "0.123 0.503 33.2"
    s = r * side / 0.2
    rect(c, 7.5, 4.9, 7.5 + s, 4.9 + s, color=FACTOR, fill=FACTOR, k=0.8, width=1.3)
    words(c, 7.5 + s / 2, 4.9 + s / 2, "one tile", size=SMALL)
    words(c, 7.7 + s, 4.9 + s / 2, "side $\\Lambda_\\mu = 0.123$ nm", pos="right")
    words(c, 7.5, 3.95, "surface $4\\pi d^2 = 0.503$ nm$^2$", pos="right")
    words(c, 7.5, 3.2, "states $0.503/0.123^2 = 33$", pos="right", color=FACTOR)
    words(c, 7.5, 2.2, "H and H$_2$ at $d$ = 0.20 nm, 300 K", pos="right", size=SMALL, color=GREY)
    words(c, 7.5, 1.6, "filled: near side, open: far side", pos="right", size=SMALL, color=GREY)
