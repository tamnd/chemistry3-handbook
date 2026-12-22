"""Shared by the figures of P2, Chapter 12, sections 3 and 4: the cell with a source, and the numbers of the text."""

from _p2_12 import ELECTRON, WATER, electron, glass, liquid, plate

from chb.figlib import BACK, tint
from chb.figlib import elements as el
from chb.figlib import physics as ph

F = 96485.33212                                                              # C/mol, exact since 2019 (codata2022)
M_AG, M_CU, M_AL, M_SN = 107.8682, 63.546, 26.9815, 118.71                   # g/mol
SILVER = el.colour("Ag")

# ---------------------------------------------------------------------------- section 3: the least push
E_ZNCU, E_WATER = 1.10, 1.229                                                # V, Chapter 11
assert round(4 * F * E_WATER / 1000) == 474                                  # kJ for 2 mol of water
assert round(4 * F * 1.8 / 1000) == 695 and round(4 * F * (1.8 - E_WATER) / 1000) == 220
PH7 = 7 * 0.05916
H_7, O_7, NA, CL = -PH7, E_WATER - PH7, -2.71, 1.36                          # V
assert round(H_7, 2) == -0.41 and round(O_7, 2) == 0.81 and round(O_7 - H_7, 2) == 1.23
assert round(CL - H_7, 2) == 1.77 and round(CL - NA, 2) == 4.07

# ---------------------------------------------------------------------------- section 4: mass from charge


def mass(q, molar, z):
    """The mass in g for the charge q in C."""
    return molar * q / (z * F)


assert round(0.100 * 3600) == 360 and round(360 / F * 1000, 2) == 3.73
assert round(mass(360, M_CU, 2), 3) == 0.119 and round(mass(360, M_AG, 1), 3) == 0.402
GRAIN = 0.06479891                                                           # g
Q_1833 = 2 * F * 0.49742 * GRAIN / 18.015                                    # C, from the water that Faraday split
assert round(Q_1833) == 345 and round(3.2 * GRAIN, 3) == 0.207 and round(mass(345, M_SN, 2), 3) == 0.212
assert round(9 * 3.2 / 0.49742, 1) == 57.9


def source(c, x, y, half=0.55, flip=False):
    """A battery in a wire at the height y. The long plate is the plus side: at the right, or at the left with flip."""
    a, b = (x - half, y), (x + half, y)
    long, short = (x + 0.12, x - 0.12) if not flip else (x - 0.12, x + 0.12)
    ph.wire(c, [a, (x - 0.12, y)])
    ph.wire(c, [(x + 0.12, y), b])
    c.segment((long, y - 0.42), (long, y + 0.42), width=1.1)
    c.segment((short, y - 0.22), (short, y + 0.22), width=2.4)
    c.text((long + (0.25 if not flip else -0.25), y + 0.42), "$+$", size="footnotesize")
    c.text((short - (0.25 if not flip else -0.25), y + 0.42), "$-$", size="footnotesize")


def tank(c, x, y, w, h, colour=WATER, k=0.72, lip=0.5):
    liquid(c, x, y, x + w, y + h, colour, k)
    glass(c, x, y, x + w, y + h + lip)


def wall(c, x, y0, y1):
    """A porous wall: ions pass, the liquids do not mix."""
    c.path([(x - 0.09, y0), (x + 0.09, y0), (x + 0.09, y1), (x - 0.09, y1)], closed=True, color=None, fill=tint("muted", 0.55),
           layer=BACK)
    for i in range(int((y1 - y0) / 0.3)):
        c.segment((x - 0.09, y0 + 0.15 + 0.3 * i), (x + 0.09, y0 + 0.15 + 0.3 * i), color="white", width=1.2)


def moving(c, x0, x1, y, n=2, r=0.15, side=1):
    """Electrons that go from x0 to x1 in a wire at the height y, with an arrow above it, or below it with side=-1."""
    for i in range(n):
        electron(c, (x0 + (x1 - x0) * (i + 0.5) / n, y), r)
    c.arrow((x0, y + 0.42 * side), (x1, y + 0.42 * side), color=ELECTRON, width=1.0)


__all__ = ["ELECTRON", "SILVER", "electron", "mass", "moving", "plate", "source", "tank", "wall"]
