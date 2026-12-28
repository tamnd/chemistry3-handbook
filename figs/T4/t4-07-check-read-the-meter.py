"""T4, Chapter 7: three cells with a voltmeter and an ammeter."""

from _t4_07 import cell, ENERGY, page, SALT_INK, says, tint, words

from chb.figlib import FULL, figure

H = 2.1


@figure("t4-07-check-read-the-meter", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Three cells of the same size, each with two meters. Cell A: 2.9 volts, 10 kiloamperes. Cell B: 2.7 volts, 8 kiloamperes. Cell C: 3.2 volts, 14 kiloamperes.")
def f(c):
    page(c, FULL, H)
    for k, (name, volts, amps) in enumerate((("A", "2.9", "10"), ("B", "2.7", "8"), ("C", "3.2", "14"))):
        x = 0.5 + 4.45 * k
        cell(c, x, 1.0, x + 2.1, 3.6, wires=0.35)
        words(c, x + 1.05, 4.5, "cell " + name)
        for y, v, ink in ((2.95, volts + " V", SALT_INK), (1.75, amps + " kA", ENERGY)):
            c.rounded_rect(x + 2.35, y - 0.35, x + 3.75, y + 0.35, 0.1, fill=tint(ink, 0.88), color=ink, width=1.0)
            words(c, x + 3.05, y, v, colour=ink)
    says(c, 13.3, 0.4, "invented")
