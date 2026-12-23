"""E1, Chapter 11, fig:led-lamp-off-lamp-on. Two photographs by Antonin Ryska: a lamp that is off and a lamp that is on."""

from chb.figlib import FULL, figure, photo


@figure("e1-11-lamp-off-lamp-on", size=(FULL, 1.9), kind="photograph",
        alt="Two photographs of lamps of clear glass. Left: a lamp that is off, with four yellow sticks between thin wires. Right: another lamp "
            "that is on, and its sticks shine with a warm golden light.")
def lamps(c):
    photo.show(c, photo.read("photos/led-lamp-off"), width=6.55, at=(0, 0))
    photo.show(c, photo.read("photos/led-lamp-on"), width=6.55, at=(6.85, 0))
    c.text((3.27, 0.25), r"\strut off")
    c.text((10.12, 0.25), r"\strut on")
