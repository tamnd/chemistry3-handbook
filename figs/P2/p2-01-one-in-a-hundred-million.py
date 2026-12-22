"""P2, Chapter 1, fig:eqp-one-in-a-hundred-million. The sealed vessel of 1912 on a line of masses with powers of ten."""

from math import log10

from _p2_01 import MARK

from chb.figlib import FULL, figure

VESSEL, SCATTER, FOUND = 109.0, 6e-6, 7e-7             # g, manley1913, p. 260
SALT = 2.17 * 0.03 ** 3                                # g, a cube of table salt with an edge of 0.3 mm
assert 5.5e-5 < SALT < 6.0e-5 and round(1e-6 / VESSEL * 1e8, 1) == 0.9
ALT = ("A horizontal line of masses in powers of ten, from 0.1 microgram to 1 kilogram. Marks from right to left: the "
       "glass vessel with its liquids, 109 g; the last digit of a kitchen scale, 0.1 g; a grain of table salt, "
       "0.06 mg; the scatter of the readings, 0.006 mg; the change that was found, 0.0007 mg.")


@figure("p2-01-one-in-a-hundred-million", size=(FULL, 1.75), alt=ALT, kind="graph")
def one_in_a_hundred_million(c):
    def at(m):
        return 1.28 * (log10(m) + 7)

    c.arrow((-0.2, 0), (at(1e3) + 0.5, 0), width=0.6)
    for p in range(-7, 4):
        c.tick((at(10.0 ** p), 0), (0, 1))
        c.label((at(10.0 ** p), 0), f"10^{{{p}}}", pos="below", tick=True, size="footnotesize")
    c.label((at(1e3) + 0.5, 0), "m\\;(\\mathrm{g})", pos="right", gap=3)
    for m, high, words, colour in (
            (VESSEL, 0.75, ("vessel and liquids", "109 g"), "ink"),
            (0.1, 0.75, ("last digit of a", "kitchen scale"), "ink"),
            (SALT, 0.75, ("a grain of salt", "0.06 mg"), "ink"),
            (SCATTER, 1.75, ("scatter of the readings", "0.006 mg"), MARK),
            (FOUND, 0.75, ("change found", "0.0007 mg"), MARK)):
        c.segment((at(m), 0), (at(m), high), color=colour, width=0.8)
        c.point((at(m), 0), color=colour, r=2.2)
        c.text((at(m), high + 0.62), words[0], color=colour)
        c.text((at(m), high + 0.22), words[1], color=colour)
