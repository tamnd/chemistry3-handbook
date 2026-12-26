"""B1, Chapter 11, fig:lip-ladder. Ten substances on a scale of permeability in powers of ten."""

import math

from _b1 import page
from _b1_11 import GREY, HEAD, ION, TAIL, heading, say
from chb.figlib import FULL, figure

H = 3.55
LEFT = (("carbon dioxide", 0.35, 0), ("acetic acid, no charge", 6.9e-3, 0.17), ("water", 3.4e-3, -0.17), ("glycerol", 5.4e-6, 0.21), ("urea", 4.0e-6, -0.21),
        ("glucose", 3.0e-11, 0), ("sucrose", 8e-14, 0))
RIGHT = ((r"$\mathrm{Cl^-}$", 6.5e-12, 0), (r"$\mathrm{K^+}$", 9.1e-13, 0), (r"$\mathrm{Na^+}$", 1.6e-13, 0))


def power(p):
    e = math.floor(math.log10(p) + 1e-9)
    return f"{p:g}" if p > 0.1 else rf"{p / 10 ** e:.1f} $\times$ $10^{{{e}}}$"


@figure("b1-11-ladder-of-permeability", size=(FULL, H), kind="graph",
        alt="An upright scale of permeability from 1 to 10 to the minus 14 centimetres in a second, each line a factor of ten. From the top: carbon dioxide 0.35, acetic acid without a charge 0.0069, water 0.0034, glycerol 5.4 times 10 to the minus 6, urea 4.0 times 10 to the minus 6, glucose 3.0 times 10 to the minus 11, sucrose 8 times 10 to the minus 14. On the other side the ions: chloride 6.5 times 10 to the minus 12, potassium 9.1 times 10 to the minus 13, sodium 1.6 times 10 to the minus 13.")
def f(c):
    page(c, FULL, H)
    y = lambda p: 0.45 + 7.35 * (math.log10(p) + 14) / 14
    a, b = 6.35, 8.15
    heading(c, 3.0, 8.5, "molecules", TAIL)
    heading(c, 10.8, 8.5, "ions", ION)
    say(c, (a + b) / 2, 8.5, "$P$, cm/s")
    for e in range(-14, 1):
        q = y(10.0 ** e)
        c.segment((a, q), (b, q), color="light", width=0.8)
        if e % 2 == 0:
            say(c, (a + b) / 2, q, "1" if e == 0 else rf"$10^{{{e}}}$", GREY)
    for x in (a, b):
        c.segment((x, y(1e-14)), (x, y(1)), color="ink", width=1.2)
    for name, p, up in LEFT:
        q, r = y(p), y(p) + up
        ink = TAIL if name in ("carbon dioxide", "acetic acid, no charge") else HEAD
        c.circle((a, q), 0.11, color=ink, fill=ink)
        c.path([(a - 0.12, q), (a - 0.3, r), (a - 0.45, r)], color=ink, width=0.8)
        say(c, a - 0.55, r, power(p) if name != "sucrose" else r"8 $\times$ $10^{-14}$", "ink", "left")
        say(c, a - 2.6, r, name, ink, "left")
    for name, p, up in RIGHT:
        q = y(p)
        c.circle((b, q), 0.11, color=ION, fill=ION)
        c.segment((b + 0.12, q), (b + 0.45, q), color=ION, width=0.8)
        say(c, b + 0.55, q, name, ION, "right")
        say(c, b + 1.45, q, power(p), "ink", "right")
