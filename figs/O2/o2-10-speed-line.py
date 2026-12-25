"""O2, Chapter 10, fig:dir-speed-line. The speed of four rings in the exchange of hydrogen, on a scale in powers of ten."""

import math

from _o2 import page
from _o2_10 import CENTRE, FACTOR, OUT, Ring, say, speed

from chb.figlib import FULL, figure

H = 2.15
SPEED = {"Cl": speed(*FACTOR["chlorobenzene"]), "": 1.0, "CH3": speed(*FACTOR["toluene"]), "OCH3": speed(*FACTOR["anisole"])}
WORDS = {"Cl": "1/26", "": "1", "CH3": "150", "OCH3": r"56\,000"}


@figure("o2-10-speed-line", size=(FULL, H), aspect="auto", kind="graph",
        alt="A line with a scale from 0.01 to 100 000, ten times more at each step. Chlorobenzene stands at 1/26, benzene at 1, toluene at 150 and anisole at 56 000.")
def line(c):
    page(c, FULL, H)
    at = lambda v: 1.0 + 1.6 * (math.log10(v) + 2)
    y = 1.35
    c.path([(0.6, y), (13.0, y)], color="ink", width=0.9, arrow="->")
    for n in range(-2, 6):
        c.segment((at(10.0 ** n), y - 0.1), (at(10.0 ** n), y + 0.1), color="ink", width=0.8)
        c.label((at(10.0 ** n), y - 0.42), {0: "1", 1: "10", -1: "0.1", -2: "0.01"}.get(n, f"10^{n}"), pos="center")
    say(c, 6.7, 0.3, "speed of the ring, benzene = 1")
    for guest, v in SPEED.items():
        colour = OUT if v < 1 else CENTRE if v > 1 else "ink"
        x = at(v)
        c.circle((x, y), 0.1, color=None, fill=colour)
        c.segment((x, y + 0.15), (x, 2.0), color=colour, width=1.0)
        say(c, x, 2.25, WORDS[guest], colour)
        r = Ring(c, x, 3.25, 0.55)
        if guest:
            r.guest(1, guest, colour)
