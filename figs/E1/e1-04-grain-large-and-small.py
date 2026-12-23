"""E1, Chapter 4, fig:sun-grains. A grain of 200 nm throws visible light about, and a grain of 30 nm hardly does; both take ultraviolet light."""

from _e1_04 import GREY, UVB, VIS, lines, page, photon, polar, quad, say, tint

from chb.figlib import FULL, MAIN, figure

SIZE = 2.6 / 200                               # cm on the page for one nm
assert (30 / 200) ** 3 < 0.0035


@figure("e1-04-grain-large-and-small", size=(FULL, 2.6), kind="drawing",
        alt="Two fields. Left: a grain of 200 nanometres. Blue light that meets it goes off to all sides, and a wave of UVB ends in it. Right: small grains of 30 nanometres. "
            "Blue light runs on between them, and UVB ends in one of them.")
def grains(c):
    page(c, FULL, 2.6)
    for x in (0.1, 6.9):
        quad(c, x, 1.45, x + 6.4, 6.0, fill="#FBFAF6", colour="muted", width=0.6)
    p = (3.7, 4.25)
    c.circle(p, 100 * SIZE, color=GREY, width=1.2, fill=tint(GREY, 0.75), layer=MAIN)
    say(c, *p, "200 nm")
    photon(c, (0.3, 4.75), (2.35, 4.75), VIS, 0.13, 4, 1.5)
    for a in (125, 55, 5, -50):
        photon(c, polar(p, a, 1.4), polar(p, a, 2.0 if a in (125, 55) else 2.45), VIS, 0.1, 2, 1.2)
    photon(c, (0.3, 3.3), (2.75, 3.3), UVB, 0.11, 8, 1.5)
    for k, (x, y) in enumerate(((8.4, 5.4), (9.8, 5.55), (11.6, 5.3), (9.0, 4.35), (10.5, 3.9), (12.2, 4.2), (8.3, 2.4), (9.9, 2.2), (11.5, 2.75), (12.4, 1.95), (10.4, 3.0), (12.5, 3.4))):
        c.circle((x, y), 15 * SIZE, color=GREY, width=0.9, fill=tint(GREY, 0.75), layer=MAIN)
    photon(c, (7.0, 4.75), (13.2, 4.75), VIS, 0.13, 11, 1.5)
    photon(c, (7.0, 3.05), (10.2, 3.02), UVB, 0.11, 10, 1.5)
    say(c, 12.35, 5.75, "30 nm", pos="center")
    lines(c, 3.3, 1.05, ("visible light flies off to all sides:", "you see white"))
    lines(c, 10.1, 1.05, ("visible light runs through:", "you see the skin below"))
    say(c, 0.3, 5.1, "blue light", VIS, "right")
    say(c, 0.3, 2.9, "UVB", UVB, "right")
    say(c, 7.1, 5.1, "blue", VIS, "right")
    say(c, 7.1, 2.65, "UVB", UVB, "right")
