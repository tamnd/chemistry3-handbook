"""M3, Chapter 6, fig:jnc-nothing-glows. A diode from the side: carriers come from both wires and meet in one thin layer."""

from _m3_06 import (
    ATOM,
    BACK,
    ELECTRON,
    FILL,
    FULL,
    GLOW,
    HOLE,
    MAIN,
    METAL,
    N_SIDE,
    P_SIDE,
    dot,
    figure,
    np,
    page,
    pl,
    say,
    visible,
    wave,
)

COLOURS = "real"


@figure("m3-06-nothing-glows-in-the-middle", size=(FULL, 2.9), kind="drawing",
        alt="A long crystal, n-type on the left and p-type on the right, with a wire at each end. Blue dots move from the left to the middle, rings from the right to the middle. Only in a "
            "thin bright layer at the border dots and rings meet, and wavy blue arrows leave there. The two thick parts are dark.")
def meeting(c):
    page(c, FULL, 2.9)
    x0, x1, y0, y1, mid = 2.2, 11.1, 2.3, 4.5, 6.65
    c.polygon([(x0, y0), (mid, y0), (mid, y1), (x0, y1)], color=None, fill=N_SIDE, layer=BACK)
    c.polygon([(mid, y0), (x1, y0), (x1, y1), (mid, y1)], color=None, fill=P_SIDE, layer=BACK)
    c.polygon([(mid - 0.35, y0), (mid + 0.35, y0), (mid + 0.35, y1), (mid - 0.35, y1)], color=None, fill=GLOW, layer=FILL)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=ATOM, width=0.9, fill=None, layer=MAIN)
    for a, b in ((x0 - 0.22, x0), (x1, x1 + 0.22)):
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], color=ATOM, width=0.7, fill=METAL, layer=FILL)
    y = (y0 + y1) / 2
    c.segment((0.9, y), (x0 - 0.22, y), color=METAL, width=2.6)
    c.segment((x1 + 0.22, y), (12.4, y), color=METAL, width=2.6)
    pl.charge(c, (0.65, y), -1, r=0.2)
    pl.charge(c, (12.65, y), 1, r=0.2)
    rng = np.random.default_rng(4)
    for i in range(6):
        for ink, x, way in ((ELECTRON, x0 + 0.45 + 0.68 * i, 1), (HOLE, x1 - 0.45 - 0.68 * i, -1)):
            h = y0 + (0.42, 1.1, 1.78)[(2 * i) % 3] + rng.uniform(-0.1, 0.1)
            dot(c, x, h, ink, r=0.12)
            if i % 2 == 0:
                c.path([(x + 0.2 * way, h), (x + 0.6 * way, h)], color=ink, width=1.1, arrow="->")
    blue = visible(467)
    for x, h in ((mid - 0.14, 2.7), (mid - 0.14, 3.4), (mid - 0.14, 4.1)):
        dot(c, x, h, r=0.1)
        dot(c, x + 0.28, h, HOLE, r=0.1)
    for dx in (-0.75, 0, 0.75):
        wave(c, (mid + 0.25 * dx, y1 + 0.1), (mid + dx, 6.2), blue, n=3, size=0.1)
    say(c, (x0 + mid) / 2, 1.85, "n-type, dark")
    say(c, (mid + x1) / 2, 1.85, "p-type, dark")
    say(c, mid + 1.15, 5.6, "light, only from here", pos="right")
    for x, ink, words in ((2.6, ELECTRON, "electron"), (7.2, HOLE, "electron hole")):
        dot(c, x, 0.65, ink, r=0.12)
        say(c, x + 0.3, 0.65, words, pos="right")
