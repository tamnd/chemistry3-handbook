"""Two oxides and the spinel, 25 kJ/mol lower, with a long row of small hills between them."""

from _m2_making import *


@figure("m2-12-allowed-but-slow", size=(FULL, 2.2), aspect="auto", kind="energy-profile",
        alt="Two levels of the Gibbs energy. On the left one mole of magnesium oxide and one mole of aluminium oxide. On the right one mole of spinel, 25.0 kilojoules lower. Between them runs a long line with many small hills of the same height, which slowly goes down.")
def slow(c):
    page(c, FULL, 2.2)
    up, down, a, b = 3.3, 1.35, 3.3, 10.0
    c.segment((0.5, up), (a, up), color=MGO, width=2.6)
    c.segment((b, down), (12.0, down), color=SPI, width=2.6)
    n = 24
    pts = []
    for k in range(n * 12 + 1):
        s = k / (n * 12)
        pts.append((a + (b - a) * s, up + (down - up) * s + 0.45 * (1 - math.cos(2 * math.pi * n * s)) / 2))
    c.path(pts, color=EDGE, width=1.3)
    c.text((1.9, 3.7), r"$\mathrm{MgO + Al_2O_3}$")
    c.text((11.0, 0.93), r"$\mathrm{MgAl_2O_4}$")
    c.segment((a + 0.1, up), (12.5, up), color=GREY, width=0.8, dash="dashed")
    c.arrow((12.3, up), (12.3, down), color="ink", width=1.5)
    c.segment((12.0, down), (12.5, down), color=GREY, width=0.8, dash="dashed")
    words(c, 12.15, 2.4, r"$-25.0$ kJ/mol", "left")
    words(c, 6.6, 4.5, "a long way: each step of an ion has its small hill")
    words(c, 0.5, 5.2, "Gibbs energy", "right", "mutedtext")
    note(c, 0.5, 0.3, "the number of hills is far larger than here", "right")
