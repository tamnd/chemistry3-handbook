"""O2, Chapter 11, fig:dzn-ring-to-cyclohexane. The levels of benzene and of what forms with one, two and three H2 (gases, 25 °C, from heats of formation)."""

from _o2 import page
from _o2_11 import CENTRE, GREY, IN, OUT, Ring, arrow, axes, say

from chb.figlib import FULL, figure

H = 3.6
STEPS = (21.7, -108.9, -118.8)                                          # kJ/mol, linstrom2026
RINGS = (("benzene", ((1, 2), (3, 4), (5, 6))), ("cyclohexadiene", ((1, 2), (5, 6))), ("cyclohexene", ((1, 2),)), ("cyclohexane", ()))


@figure("o2-11-ring-to-cyclohexane", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four levels from left to right, joined by arrows. Benzene is at zero. The ring with two double bonds lies 21.7 kJ/mol higher, the ring with one double bond 108.9 below that, and cyclohexane 118.8 lower still. The skeletons of the four rings stand above their levels.")
def stairs(c):
    page(c, FULL, H)
    axes(c, 0.7, 0.55, 13.3, 8.95, across="one H$_2$ after the other", up="energy")
    level, y = 0.0, lambda e: 6.55 + 0.0225 * e
    for n, (name, double) in enumerate(RINGS):
        x = 2.1 + 3.1 * n
        c.segment((x - 0.85, y(level)), (x + 0.85, y(level)), color=CENTRE if n in (0, 3) else "ink", width=2.4)
        Ring(c, x, y(level) + 1.0, 0.5, double)
        say(c, x, y(level) - (0.78 if n == 1 else 0.32), name)
        if n < 3:
            new = level + STEPS[n]
            up = STEPS[n] > 0
            arrow(c, (x + 0.95, y(level)), (x + 2.15, y(new)), colour=OUT if up else IN, width=1.3)
            say(c, x + (1.45 if up else 1.75), (y(level) + y(new)) / 2 + (0.65 if up else 0.35), f"+{STEPS[n]}" if up else f"−{-STEPS[n]}", OUT if up else IN, pos="center" if up else "right")
            level = new
    c.segment((3.0, y(0)), (12.6, y(0)), color=GREY, width=0.6, dash="dotted")
    c.path([(12.35, y(0)), (12.35, y(level) + 0.05)], color=GREY, width=0.9, arrow="->")
    say(c, 12.5, y(-45), "−206.0", GREY, pos="right")
    say(c, 3.3, 1.2, "all numbers in kJ/mol", GREY)
