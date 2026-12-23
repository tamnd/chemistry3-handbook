"""O1, Chapter 8, fig:sub-gas. Rate constants of cyanide ions with three iodides in a gas, from the table in Hamlin, Swart and Bickelhaupt (2018)."""

from _o1_08 import IN, page, tint, words

from chb.figlib import WIDE, figure

GAS = (("iodomethane", 12.8, "12.8"), ("iodoethane", 2.99, "2.99"), ("2-iodo-2-methylpropane", 0.1, "less than 0.1"))


@figure("o1-08-gas-tells-the-same", size=(WIDE, 1.75), kind="graph",
        alt="Three bars. Iodomethane 12.8, iodoethane 2.99, and for 2-iodo-2-methylpropane an open bar at less than 0.1, too short to see its length.")
def gas(c):
    page(c, WIDE, 1.75)
    x0, x1 = 4.3, 9.4
    X = lambda k: x0 + (x1 - x0) * k / 14
    for n in range(0, 15, 2):
        c.segment((X(n), 1.15), (X(n), 4.2), color=tint("ink", 0.85), width=0.6)
        if n % 4 == 0:
            c.text((X(n), 0.8), "%d" % n)
    words(c, (x0 + x1) / 2, 0.25, r"rate constant in $10^{-11}\ \mathrm{cm^3/s}$", "mutedtext")
    for y, (name, k, say) in zip((3.7, 2.7, 1.7), GAS, strict=True):
        words(c, x0 - 0.2, y, name, "ink", "left")
        c.polygon([(x0, y - 0.24), (X(k), y - 0.24), (X(k), y + 0.24), (x0, y + 0.24)], fill=IN if k > 1 else "white", color=IN, width=0.9)
        w = 0.2 * len(say)
        if k < 5:
            c.polygon([(X(k) + 0.08, y - 0.24), (X(k) + 0.2 + w, y - 0.24), (X(k) + 0.2 + w, y + 0.24), (X(k) + 0.08, y + 0.24)], fill="white", color=None)
        words(c, X(k) + 0.15, y, say, "ink", "right")
