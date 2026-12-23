"""P3, Chapter 6, fig:gib-burn-or-cell. One mole of hydrogen in a flame and in the best cell, with the same start and the same end."""

from _p3_06 import GREY, STOCK, border, ce, crossing, page, say, tint
from _p3_border import balance

from chb.figlib import FULL, figure

H = 3.0
DH, W, Q = -285.83, -237.14, -48.69
balance([W, Q], DH, 0.01)


def flame(c, x, y, s):
    """A flame with its foot at (x, y)."""
    half = [(0, 0), (0.34, 0.14), (0.42, 0.5), (0.24, 0.95), (0.05, 1.45)]
    pts = [(x + s * a, y + s * b) for a, b in half] + [(x - s * a, y + s * b) for a, b in reversed(half)]
    c.polygon(pts, fill=tint("#D97706", 0.45), color="#D97706", width=0.9)


@figure("p3-06-burn-or-cell", size=(FULL, H), kind="drawing",
        alt="Two dashed borders. Left a flame: hydrogen and oxygen become water, and one broad arrow of heat leaves, 285.8 kilojoules. Right a cell with two plates: 237.1 kilojoules leave as work and "
            "48.7 as heat. Between them: the same start and the same end.")
def two_ways(c):
    page(c, FULL, H)
    a = border(c, 2.6, 4.75, 4.0, 2.9, name="in a flame")
    b = border(c, 9.0, 4.75, 4.0, 2.9, name="in the best cell")
    flame(c, 2.6, 4.45, 1.0)
    for x, t in ((8.25, "-"), (9.75, "+")):
        c.polygon([(x - 0.12, 4.5), (x + 0.12, 4.5), (x + 0.12, 5.75), (x - 0.12, 5.75)], fill=tint(GREY, 0.3), color=STOCK, width=0.8)
        say(c, x + (-0.35 if t == "-" else 0.35), 5.05, f"${t}$")
    c.polygon([(8.4, 4.5), (9.6, 4.5), (9.6, 5.5), (8.4, 5.5)], fill=tint("#0284C7", 0.8), color=None)
    c.path([(8.25, 5.75), (8.25, 5.98), (9.75, 5.98), (9.75, 5.75)], color=STOCK, width=0.9)
    for x in (2.6, 9.0):
        say(c, x, 3.95, ce("H2 + 1/2 O2 -> H2O"))
    crossing(c, a, "bottom", "heat", DH, unit="kJ", full=-DH, digits=1, length=1.65, inside=0.25)
    crossing(c, b, "bottom", "heat", Q, unit="kJ", full=-DH, digits=1, length=1.65, inside=0.25)
    crossing(c, b, "right", "work", W, unit="kJ", full=-DH, digits=1, length=2.2, words="$w'$ = $-237.1$ kJ")
    say(c, 5.8, 5.2, "same start", "mutedtext")
    say(c, 5.8, 4.7, "same end", "mutedtext")
    say(c, 5.8, 1.6, r"$\Delta H = -285.8$ kJ", "ink")
    say(c, 5.8, 1.1, "in both", "mutedtext")
