"""P6, Chapter 12, fig:ups-coins. Ten throws of a coin make a chain of ten links."""

from _p6_12 import BACK, ENERGY, FULL, GREY, MANY, MARK, SMALL, WAY, link, page, tint, words

from chb.figlib import figure


@figure("p6-12-chain-by-coins", size=(FULL, 3.2), kind="drawing",
        alt="Ten throws, H T H H T H T T H H, and beside them ten links, one under the other. A link for H points to the right, one "
        "for T to the left. The end lies two links to the right of the start.")
def f(c):
    page(c, FULL, 3.2)
    throws = "HTHHTHTTHH"
    assert sum(1 if t == "H" else -1 for t in throws) == 2
    x, a, h = 7.0, 1.05, 0.56
    for i in range(-2, 4):
        c.segment((x + a * i, 1.0), (x + a * i, 7.0), color=tint(GREY, 0.65), width=0.6, layer=BACK)
        words(c, x + a * i, 0.7, "0" if i == 0 else f"${i:+d}$", size=SMALL)
    words(c, 1.6, 7.45, "throw")
    words(c, 3.2, 7.45, "coin")
    c.circle((x, 6.85), 0.11, fill="ink", color="ink", layer=MARK)
    words(c, x, 7.45, "start")
    u = x
    for i, t in enumerate(throws):
        y = 6.55 - h * i
        words(c, 1.6, y, f"{i + 1}")
        c.circle((3.2, y), 0.22, color=MANY, width=0.9, fill=tint(MANY, 0.75))
        words(c, 3.2, y, t, size=SMALL)
        v = link(c, u, y, t == "H", a)
        if i:
            c.segment((u, y + h), (u, y), color=GREY, width=0.7, dash="dashed")
        u = v
    assert abs(u - x - 2 * a) < 1e-9
    c.circle((u, y), 0.11, fill="ink", color="ink", layer=MARK)
    words(c, u + 0.3, y, "end, 2 links to the right", pos="right")
    words(c, 10.9, 5.9, "H: link to the right", color=WAY)
    words(c, 10.9, 5.3, "T: link to the left", color=ENERGY)
