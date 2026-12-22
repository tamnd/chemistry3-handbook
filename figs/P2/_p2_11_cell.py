"""The numbers of P2, Chapter 11, from section 2 on, for its figures. Each number of the text is checked here."""

from _p2_11 import glass, liquid, plate

from chb.figlib import BACK, tint

# ---------------------------------------------------------------------------- section 2: the tube of the breath tester
N_CR = 0.75e-3 / 294.18                                                      # mol of K2Cr2O7 in the tube (patent)
ETHANOL_MG = 1.5 * N_CR * 46.07 * 1000                                       # mg of ethanol that it can oxidize
assert round(N_CR * 1e6, 2) == 2.55 and round(1.5 * N_CR * 1e6, 2) == 3.82 and round(ETHANOL_MG, 3) == 0.176
assert round(100 * (0.187 / ETHANOL_MG - 1)) == 6

# ---------------------------------------------------------------------------- section 3: one hour of the cell
F = 96485.33212                                                              # C/mol
E_CHARGE = 1.602176634e-19                                                   # C
CHARGE = 0.0100 * 3600                                                       # C, 10 mA for one hour
MOL_E = CHARGE / F
assert round(MOL_E * 1e4, 2) == 3.73 and round(MOL_E / 2 * 1e4, 2) == 1.87
assert round(MOL_E / 2 * 65.38 * 1000, 1) == 12.2 and round(MOL_E / 2 * 63.546 * 1000, 1) == 11.9      # mg
assert round(0.0100 / E_CHARGE / 1e16, 1) == 6.2                             # charges each second
# two beakers without a bridge, as two balls of radius 4.0 cm with the charges +Q and -Q: the current stops when 2kQ/r is E
K_COULOMB = 8.9875517923e9
Q_STOP = 1.10 * 0.040 / (2 * K_COULOMB)
assert round(Q_STOP * 1e12, 1) == 2.4 and round(Q_STOP / E_CHARGE / 1e7, 1) == 1.5
assert round(Q_STOP / 0.0100 * 1e9, 2) == 0.24                               # ns, at 10 mA
assert round(CHARGE / Q_STOP / 1e13, 1) == 1.5

# ---------------------------------------------------------------------------- the drawing of a cell
LEFT, RIGHT, WIDE_B, HIGH = 0.0, 5.6, 3.4, 2.5                               # the two beakers, their width and the liquid
TOP = 4.9                                                                    # the height of the wire


def beakers(c, colours, k=(0.93, 0.6)):
    """Two beakers with their liquids."""
    for x, colour, kk in zip((LEFT, RIGHT), colours, k, strict=True):
        liquid(c, x, 0, x + WIDE_B, HIGH, colour, kk)
        glass(c, x, 0, x + WIDE_B, HIGH + 0.55)


def bridge(c, fill="muted"):
    """The salt bridge: a bent tube with liquid, with an end in each beaker."""
    x0, x1, y0, y1, w = LEFT + 2.55, RIGHT + 0.85, 1.55, 3.95, 0.6
    pts = [(x0, y0), (x0, y1), (x1, y1), (x1, y0), (x1 - w, y0), (x1 - w, y1 - w), (x0 + w, y1 - w), (x0 + w, y0)]
    c.path(pts, closed=True, width=0.9, fill=tint(fill, 0.82), layer=BACK)
    return x0, x1, y0, y1, w


def metals(c, colours, thick=(0.5, 0.5)):
    """The two strips, each near the outer wall. Returns the places of their tops."""
    xl, xr = LEFT + 0.55, RIGHT + WIDE_B - 0.55
    plate(c, xl, 0.35, xl + thick[0], 3.6, colours[0])
    plate(c, xr - thick[1], 0.35, xr, 3.6, colours[1])
    return xl + thick[0] / 2, xr - thick[1] / 2
