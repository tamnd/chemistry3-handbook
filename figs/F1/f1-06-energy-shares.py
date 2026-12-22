"""F1, Chapter 6, fig:var-energy-shares. Where the heat goes: into faster atoms, and into a lifted piston."""

from _f1_06 import HOLD_P, HOLD_V
from _f1_06c import FREE, LIFT, MOTION

from chb.figlib import WIDE, figure, tint

CM = 10.0 / FREE


@figure("f1-06-energy-shares", size=(WIDE, 1.35), kind="graph",
        alt="Two bars of heat for ten kelvin. With the piston locked the bar is 124.7 joules, and all of it makes the atoms faster. With "
            "the piston free the bar has the same part of 124.7 joules and a second part of 83.1 joules that lifts the piston.")
def energy_shares(c):
    for y, name, parts in ((1.3, "locked", ((MOTION, HOLD_V),)), (0.0, "free", ((MOTION, HOLD_V), (LIFT, HOLD_P)))):
        x = 0.0
        c.text((-0.2, y + 0.4), name, pos="left")
        for joule, color in parts:
            c.polygon([(x, y), (x + joule * CM, y), (x + joule * CM, y + 0.8), (x, y + 0.8)], fill=tint(color, 0.7), color=color, width=0.9)
            c.text((x + joule * CM / 2, y + 0.4), f"{joule:.1f} J", pos="center", color=color)
            x += joule * CM
    c.text((MOTION * CM / 2, -0.35), "faster atoms", pos="center", color=HOLD_V)
    c.text(((MOTION + LIFT / 2) * CM, -0.35), "lifts the piston", pos="center", color=HOLD_P)
