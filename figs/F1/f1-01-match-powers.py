"""F1, Chapter 1, fig:uni-match-powers. Four products of a way and a diffusion coefficient, and their units."""

from _f1_01 import UNIT, WHOLE

from chb.figlib import FULL, figure, tint

# name on top, name below, the powers of x and D, the unit, what it is
CARDS = [(r"$x\,D$", "", 1, 1, "m³/s", "a volume per time"), ("$x$", "$D$", 1, -1, "s/m", "a time per way"),
         ("$D$", "$x$", -1, 1, "m/s", "a speed"), ("$x^2$", "$D$", 2, -1, "s", "a time")]


@figure("f1-01-match-powers", size=(FULL, 1.75), kind="drawing",
        alt="Four cards. x times D has the unit cubic metre per second, a volume per time. x over D has second per metre, a time per way. D "
            "over x has metre per second, a speed. x squared over D has the second, and it is a time. The last card is marked.")
def match_powers(c):
    c.fixed = 1.0
    for i, (top, low, a, b, unit, words) in enumerate(CARDS):
        metre, second = a + 2 * b, -b
        assert {"m³/s": (3, -1), "s/m": (-1, 1), "m/s": (1, -1), "s": (0, 1)}[unit] == (metre, second)
        x, good = 1.6 + 3.36 * i, unit == "s"
        c.polygon([(x - 1.55, 0), (x + 1.55, 0), (x + 1.55, 4.0), (x - 1.55, 4.0)], fill=tint(WHOLE, 0.85) if good else "#F6F4EE",
                  color=WHOLE if good else "muted", width=1.8 if good else 0.8)
        if low:
            c.text((x, 3.35), top, pos="center")
            c.segment((x - 0.45, 2.92), (x + 0.45, 2.92), color="ink", width=0.9)
            c.text((x, 2.5), low, pos="center")
        else:
            c.text((x, 2.92), top, pos="center")
        c.text((x, 1.45), unit, pos="center", color=UNIT)
        c.text((x, 0.55), words, pos="center", color=WHOLE if good else "ink")
