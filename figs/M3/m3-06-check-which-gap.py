"""M3, Chapter 6, fig:jnc-check-gap. Three gaps on the scale of energy, with the part that an eye sees."""

from _m3_06 import FULL, ev, figure, page, pl, say, strip

COLOURS = "real"
A, B, C = 1.32, 2.30, 3.42
assert round(A, 2) == round(ev(940), 2) and round(ev(B)) == 539


@figure("m3-06-check-which-gap", size=(FULL, 1.8), kind="spectrum",
        alt="A scale of energy from 1.0 to 4.0 electronvolts. The colours that an eye sees lie between about 1.7 and 3.2, red on the left and violet on the right. Three marks: A at 1.32 "
            "left of the red, B at 2.3 in the green, C at 3.42 right of the violet.")
def marks(c):
    page(c, FULL, 1.8)
    f = pl.Frame(c, (1.0, 4.0), (0, 1), box=(0.7, 1.5, 12.7, 2.5))
    strip(c, f, 1.5, 2.5)
    c.segment((0.7, 1.5), (12.7, 1.5), color="ink", width=0.9)
    for e in (1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0):
        x = f(e, 0)[0]
        c.segment((x, 1.5), (x, 1.35), color="ink", width=0.8)
        say(c, x, 1.05, f"{e:.1f}")
    for e, name in ((A, "A"), (B, "B"), (C, "C")):
        x = f(e, 0)[0]
        c.segment((x, 1.5), (x, 3.25), color="ink", width=1.4)
        say(c, x, 3.6, name)
    say(c, 6.7, 0.45, "energy of one photon / eV")
    say(c, f(1.37, 0)[0], 2.85, "infrared", pos="right", color="mutedtext")
    say(c, f(3.5, 0)[0], 2.0, "ultraviolet", pos="right", color="mutedtext")
