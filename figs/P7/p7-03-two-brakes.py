"""P7, Chapter 3, fig:com-two-brakes. What seven salts and acids lose at 2 mmol/L and 18 degrees Celsius."""

import math

from _p7 import STRUT, measured, page
from _p7_01 import rows, water_viscosity
from _p7_03 import names
from _p7_numbers import E_CHARGE, EPS_0, F, K_B, N_A

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SHOWN = {"KCl": ("KCl", "above"), "NaCl": ("NaCl", "below"), "AgNO3": ("AgNO_3", "below right"), "NH4Cl": ("NH_4Cl", "above"), "HCl": ("HCl", "below"),
         "HNO3": ("HNO_3", "right"), "CH3COONa": ("CH_3COONa", "above")}


def eps(celsius):
    """The relative permittivity of water, the short formula of IAPWS 2011 for 1 bar."""
    t = (celsius + 273.15) / 300
    return -43.7527 * t**-0.05 + 299.504 * t**-1.47 - 399.364 * t**-2.11 + 221.327 * t**-2.31


def wind(celsius):
    """What the wind takes from the molar conductivity of a salt with single charges, in 1e-4 S m^2/mol at 1 mol/L."""
    lam = math.sqrt(eps(celsius) * EPS_0 * K_B * (celsius + 273.15) / (2 * E_CHARGE**2 * 1000 * N_A))
    return 2e4 * F * E_CHARGE / (6 * math.pi * water_viscosity(celsius) * lam)


assert round(wind(25), 1) == 60.6 and round(wind(18), 1) == 51.0
TABLE = {}
for r in rows("ions-1920", "table-422"):
    TABLE.setdefault(r["substance"], {})[float(r["c_mmol_L"])] = float(r["Lambda_18C"])
KEYS = [k for k in TABLE if k in SHOWN]
assert len(KEYS) == 7


def loss(limit):
    return (wind(18) + 0.230 * limit) * math.sqrt(0.002)


@figure("p7-03-two-brakes", size=(FULL, 2.9), kind="graph",
        alt="The loss at 2 mmol/L against the molar conductivity at the limit, from 0 to 400. A straight line starts at 2.3 and rises to 6.4. A dashed line "
            "stays at 2.3, the part of the wind. Seven dots from sodium acetate near 80 to hydrochloric acid near 380 lie on the line or near it. "
            "Ammonium chloride lies 1.0 above it.")
def two(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 400), (0, 7), box=(1.4, 1.35, 11.0, 6.2))
    f.axes("", "", "", "", xticks=(0, 100, 200, 300, 400), yticks=(0, 1, 2, 3, 4, 5, 6, 7), over=0.15)
    names(c, f, r"$\Lambda^\circ$, in $10^{-4}\ \mathrm{S\,m^2/mol}$", "loss at 2 mmol/L, same unit", down=0.85, up=0.25)
    f.curve(([0, 400], [loss(0), loss(400)]), width=1.4)
    f.curve(([0, 400], [loss(0), loss(0)]), color="ink", dash="dashed", width=1.0)
    c.text(f(405, loss(400)), STRUT + "both", pos="right", color="accent", gap=2)
    c.text(f(405, loss(0)), STRUT + "wind", pos="right", gap=2)
    for k in KEYS:
        words, side = SHOWN[k]
        p = f(TABLE[k][0.0], TABLE[k][0.0] - TABLE[k][2.0])
        measured(c, [p])
        c.label(p, rf"\mathrm{{{words}}}", pos=side, gap=9 if words == "AgNO_3" else 4)
