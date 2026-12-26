"""P6, Chapter 7, fig:keq-floor-of-hd. Twice the floor of HD against the floors of H2 and D2 together."""

from _p6_07 import D_E0, ENERGY, FLOORS, FULL, GREY, MANY, SMALL, STEP, WAY, arrow, gas, page, rect, words

from chb.figlib import figure


@figure("p6-07-floor-of-hd", size=(FULL, 2.6), kind="energy-profile",
        alt="Left two bars on each other: 2170 for H2 and 1542 for D2, together 3713 per centimetre. Right two bars of 1884 for HD, together "
            "3767. A lens shows the tops: the right one is 54.8 per centimetre higher, and this is 655 joule per mole.")
def f(c):
    page(c, FULL, 2.6)
    y0, k = 0.85, 4.3 / 3767.3
    for x, two in ((1.2, (("D2", MANY, "D$_2$"), ("H2", WAY, "H$_2$"))), (3.7, (("HD", ENERGY, "HD"), ("HD", ENERGY, "HD")))):
        y = y0
        for n, color, name in two:
            h = k * FLOORS[n]
            rect(c, x, y, x + 1.7, y + h, color=color, fill=color, k=0.8, width=0.9)
            words(c, x + 0.85, y + h / 2, f"{name} {FLOORS[n]:.0f}", color=color)
            y += h
    words(c, 3.2, 0.4, "lowest levels, in cm$^{-1}$", size=SMALL, color=GREY)
    a, b = FLOORS["H2"] + FLOORS["D2"], 2 * FLOORS["HD"]
    assert f"{a:.0f} {b:.0f} {STEP:.1f} {D_E0:.0f}" == "3713 3767 54.8 655"
    rect(c, 1.0, y0 + k * a - 0.22, 5.6, y0 + k * b + 0.22, color=GREY, width=0.7)
    for y, yy in ((y0 + k * a - 0.22, 0.85), (y0 + k * b + 0.22, 5.9)):
        c.segment((5.6, y), (6.6, yy), color=GREY, width=0.5, dash="dashed")
    rect(c, 6.6, 0.85, 12.9, 5.9, color=GREY, width=0.9)
    s = 0.045                                                                       # cm for one wave number in the lens
    ya, yb = 2.1, 2.1 + s * STEP
    c.segment((6.6, ya), (9.3, ya), color=WAY, width=2.0)
    c.segment((9.9, yb), (12.9, yb), color=ENERGY, width=2.0)
    c.segment((9.3, ya), (12.9, ya), color=GREY, width=0.6, dash="dashed")
    words(c, 7.95, ya + 0.32, f"H$_2$ + D$_2$: {a:.0f}", color=WAY)
    words(c, 11.4, yb + 0.32, f"2 HD: {b:.0f}", color=ENERGY)
    arrow(c, (10.3, ya), (10.3, yb), color=ENERGY, width=1.5)
    words(c, 10.5, (ya + yb) / 2 + 0.25, f"{STEP:.1f} cm$^{{-1}}$", pos="right", color=ENERGY)
    words(c, 10.5, (ya + yb) / 2 - 0.25, f"= {D_E0:.0f} J/mol", pos="right", color=ENERGY)
    gas(c, 7.3, 1.45, "HH", r=0.2)
    gas(c, 8.5, 1.45, "DD", r=0.2)
    gas(c, 10.9, 5.45, "HD", r=0.2)
    gas(c, 12.1, 5.45, "HD", r=0.2)
