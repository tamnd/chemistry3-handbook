"""M3, Chapter 6, fig:jnc-problem-string. Three diodes and a resistor in a row on a source of 12 V."""

from _m3_06 import ATOM, FILL, FULL, figure, page, pl, say, visible, wave

COLOURS = "real"


def diode(c, x, y, ink):
    """The sign of a diode, forward to the right, with two small wavy arrows."""
    c.polygon([(x - 0.3, y - 0.35), (x - 0.3, y + 0.35), (x + 0.3, y)], color=ATOM, width=1.1, fill="white", layer=FILL)
    c.segment((x + 0.3, y - 0.35), (x + 0.3, y + 0.35), color=ATOM, width=1.6)
    for d in (0, 0.35):
        wave(c, (x - 0.1 + d, y + 0.45), (x + 0.3 + d, y + 1.15), ink, n=2, size=0.07)


@figure("m3-06-problem-string-of-lamps", size=(FULL, 2.2), kind="apparatus",
        alt="A circuit with a source of 12 volts at the bottom. In the upper wire stand a resistor and then three signs for lamps, each marked with 3.0 volts. All point from plus to minus.")
def string(c):
    page(c, FULL, 2.2)
    top, low, a, b = 3.3, 1.0, 1.4, 11.9
    c.path([(a, top), (a, low), (6.53, low)], color="ink", width=pl.PART)
    c.path([(b, top), (b, low), (6.77, low)], color="ink", width=pl.PART)
    c.segment((6.53, low - 0.42), (6.53, low + 0.42), color="ink", width=1.4)
    c.segment((6.77, low - 0.24), (6.77, low + 0.24), color="ink", width=3.4)
    pl.charge(c, (5.95, low + 0.38), 1, r=0.18)
    pl.charge(c, (7.35, low + 0.38), -1, r=0.18)
    say(c, 8.3, low + 0.4, "12 V")
    pl.resistor(c, (a, top), (4.4, top), None, size=1.2, iec=True)
    say(c, 2.9, top + 0.65, "R = ?")
    xs = (5.5, 8.0, 10.5)
    for p, q in zip((4.4, 5.8, 8.3, 10.8), (5.2, 7.7, 10.2, b), strict=True):
        c.segment((p, top), (q, top), color="ink", width=pl.PART)
    for x in xs:
        diode(c, x, top, visible(467))
        say(c, x, top - 0.7, "3.0 V")
    c.path([(1.75, top - 0.45), (2.75, top - 0.45)], color="accent", width=1.2, arrow="->")
    say(c, 2.25, top - 0.8, "20 mA")
