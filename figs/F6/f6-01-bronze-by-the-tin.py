"""F6, Chapter 1, fig:fcm-tin. The share of tin in bronze, in percent of the mass.

Nebra: Dieck and others 2024. Pins and daggers near Vesuvius: De Falco and others 2025. Balkans: Gavranovic and others 2022. Bells: the
encyclopedia page on bronze."""

from _f6_01 import COPPER, FULL, GREY, SOURCE, figure, page, say, tint

ROWS = (("the disc from Nebra", 2.56, None, "2.6"), ("pins from near Vesuvius", 1.5, 9.2, "1.5 to 9.2"), ("daggers from near Vesuvius", 6.2, 14.5, "6.2 to 14.5"),
        ("an axe from the Balkans", 0, None, "none"), ("a brooch from the Balkans", 1.85, None, "1.9"), ("a pin from the Balkans", 10.1, None, "10.1"),
        ("bells", 20, 23, "20 to 23"))
X0, X1 = 4.6, 13.1


@figure("f6-01-bronze-by-the-tin", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Seven rows on a scale from 0 to 25 percent of tin. Nebra 2.6. Pins 1.5 to 9.2. Daggers 6.2 to 14.5. An axe from the Balkans has none, a brooch 1.9, a pin 10.1. Bells 20 to 23.")
def tin(c):
    page(c, FULL, 2.5)
    at = lambda v: X0 + v / 25 * (X1 - X0)
    for v in range(0, 26, 5):
        c.segment((at(v), 0.95), (at(v), 6.2), color="light", width=0.6)
        say(c, at(v), 0.65, str(v), color=GREY)
    c.segment((X0, 0.95), (X1, 0.95), color="ink", width=0.9)
    say(c, (X0 + X1) / 2, 0.2, "tin, in percent of the mass")
    for k, (name, a, b, words) in enumerate(ROWS):
        y = 5.85 - 0.74 * k
        say(c, X0 - 0.25, y, name, pos="left")
        if b:
            c.rounded_rect(at(a), y - 0.14, at(b), y + 0.14, 0.05, color=COPPER, width=1.0, fill=tint(COPPER, 0.45))
        else:
            c.circle((at(a), y), 0.12, color=SOURCE, fill=SOURCE, width=0.4)
        say(c, at(b or a) + (0.2 if k < 6 else 0), y if k < 6 else y + 0.4, words, pos="right" if k < 6 else "left", color=GREY)
