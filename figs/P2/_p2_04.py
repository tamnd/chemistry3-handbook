"""Shared by the figures of P2, Chapter 4: the colours of the chapter and the numbers of the text.

The system is always teal (the accent), its surroundings are always orange, and water is always the same light blue.
Each number that the text of the chapter gives is checked here with an `assert`.
"""

import csv
import importlib.util
import itertools
import math
import random
from pathlib import Path

import yaml

from chb.figlib import BACK, tint
from chb.figlib import chem as ch

SURR = "#B45309"         # the surroundings, and the heat that goes to them
WATER = "#2B6CB0"        # ice and water
DYE = "#86198F"          # a dye
ZERO_C = 273.15          # K

# ---------------------------------------------------------------------------------------- energies of Section 4.1, kJ/mol
M_WATER = 18.015                                       # g/mol
DH_FUS = 333.427 * M_WATER                             # J/mol, ice to water at 0 °C (feistel2006, table 19)
assert round(DH_FUS) == 6007
T0 = 298.15                                            # K, the temperature of the table
ROOT = Path(__file__).resolve().parents[2]
TABLE = yaml.safe_load((ROOT / "thermo" / "nbs270.yaml").read_text())["species"]    # wagman1968


def of(key, *terms):
    """The sum of a value of the table over (coefficient, species); the products count plus and the reactants minus."""
    return sum(n * TABLE[name][key] for n, name in terms)


VAPORIZE = ((1, "H2O(g)"), (-1, "H2O(l)"))
PACK = ((1, "NH4+(aq)"), (1, "NO3-(aq)"), (-1, "NH4NO3(cr)"))
DH_VAP, DH_PACK = of("dfH", *VAPORIZE), of("dfH", *PACK)                                  # kJ/mol
assert round(DH_VAP) == 44 and round(DH_PACK, 2) == 25.69
assert round(TABLE["H2O(l)"]["Cp"] / M_WATER, 2) == 4.18                               # J/(g K), the coffee


# ------------------------------------------------------------------------------------------------- things that you can see
def cube(c, x, y, a=1.0, melt=0.0, **kw):
    """An ice cube with the lower left corner of its front at (x, y). melt > 0 makes it lower and rounder, and gives it
    a puddle of the volume that it has lost."""
    if melt:
        puddle(c, x + 0.62 * a, y + 0.02 * a, a * (0.75 + 0.4 * melt))
    k = 1 - melt
    if k <= 0.02:
        return
    s = a * k ** (1 / 3)
    x += (a - s) / 2
    d = 0.36 * s
    faces = (([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], 0.80),
             ([(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)], 0.92),
             ([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], 0.66))
    for pts, t in faces:
        c.path(pts, closed=True, color=WATER, width=0.8, fill=tint(WATER, t))
    c.segment((x + 0.2 * s, y + 0.55 * s), (x + 0.2 * s, y + 0.8 * s), color="white", width=1.4)


def puddle(c, x, y, r):
    """Water on a table, seen a little from above."""
    pts = [(x + r * (1 + 0.06 * math.sin(3 * t)) * math.cos(t), y + 0.24 * r * math.sin(t))
           for t in (2 * math.pi * i / 60 for i in range(60))]
    c.path(pts, closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.8), layer=BACK)

# ------------------------------------------------------------------------------------------ counting, Section 4.2
W_100 = math.comb(100, 50)
assert f"{W_100:.3e}" == "1.009e+29" and f"{2 ** 100:.3e}" == "1.268e+30"
assert round(100 * W_100 / 2 ** 100) == 8
assert round(100 * sum(math.comb(100, k) for k in range(40, 61)) / 2 ** 100) == 96
assert f"{2 ** 100 * 10 / 3.156e7:.0e}" == "4e+23" and f"{2 ** 100 / 1e9 / 3.156e7:.0e}" == "4e+13"
assert math.comb(20, 10) == 184756 and math.comb(10, 5) == 252
assert f"{math.comb(200, 10):.1e}" == "2.2e+16" and f"{2 ** 40:.1e}" == "1.1e+12"


def ways(places, packets):
    """The number of ways to share the packets among the places."""
    return math.comb(places + packets - 1, packets)


assert [ways(3, k) * ways(3, 4 - k) for k in range(5)] == [15, 30, 36, 30, 15] and ways(6, 4) == 126
_far = sum(ways(25, k) * ways(25, 50 - k) for k in range(40, 51))
assert round(ways(50, 50) / _far) == 861


def blocks(c, x, y, places, colour, cols=5, a=1.0):
    """A solid as a square grid of places; each place shows its packets as dots. (x, y) is the upper left corner."""
    spots = {1: ((0, 0),), 2: ((-1, 0), (1, 0)), 3: ((-1, -1), (1, -1), (0, 1)), 4: ((-1, -1), (1, -1), (-1, 1), (1, 1)),
             5: ((-1, -1), (1, -1), (-1, 1), (1, 1), (0, 0)), 6: ((-1, -1), (1, -1), (-1, 1), (1, 1), (-1, 0), (1, 0))}
    for i, n in enumerate(places):
        px, py = x + a * (i % cols), y - a * (i // cols)
        c.path([(px, py), (px + a, py), (px + a, py - a), (px, py - a)], closed=True, color="muted", width=0.5,
               fill=tint(colour, 0.93))
        for dx, dy in spots.get(n, ()):
            c.circle((px + a / 2 + 0.26 * a * dx, py - a / 2 + 0.26 * a * dy), 0.11 * a, color=colour, fill=colour)


# ----------------------------------------------------------------------------------------- entropy and heat, Section 4.3
K_B, N_A = 1.380649e-23, 6.02214076e23                # exact, J/K and 1/mol
assert f"{TABLE['H2O(l)']['S'] / K_B / math.log(10):.1e}" == "2.2e+24"                    # the digits of W for a mole of water
assert f"{N_A * K_B * math.log(2):.2f}" == "5.76" and f"{N_A * math.log10(2):.1e}" == "1.8e+23"
_gain, _loss = 836 / 293.15, 836 / 332.65                                                 # the coffee and the room, J/K
assert (f"{_gain:.3f}", f"{_loss:.3f}", f"{_gain - _loss:.3f}") == ("2.852", "2.513", "0.339")
assert f"{(_gain - _loss) / K_B:.1e}" == "2.5e+22" and round((_gain - _loss) / K_B / math.log(10) / 1e22, 1) == 1.1


def melt(t, steps=1000):
    """The enthalpy and the entropy of melting at t, with the heat capacities of ice (feistel2006, table 13) and water."""
    h, s, d = DH_FUS, DH_FUS / ZERO_C, (t - ZERO_C) / steps
    for i in range(steps):
        x = ZERO_C + (i + 0.5) * d
        ice = (1999.98 + (2073.48 - 1999.98) * (x - 260) / 10) * M_WATER / 1000
        c = TABLE["H2O(l)"]["Cp"] - ice
        h, s = h + c * d, s + c * d / x
    return h, s


_h, _s = melt(ZERO_C - 10)
assert f"{_s - _h / (ZERO_C - 10):.2f}" == "-0.81"


# ---------------------------------------------------------------------------------------- measuring entropy, Section 4.4
R = N_A * K_B                                                                             # J/(mol K)
_spec = importlib.util.spec_from_file_location("iapws_ice_water", ROOT / "data" / "P2" / "iapws-ice-water" / "fetch.py")
WATER_DATA = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(WATER_DATA)
MOL = M_WATER / 1000                                                                      # kg/mol


def cp_ice(t):
    """The heat capacity of ice, J/(mol K) (iapws2009)."""
    return WATER_DATA.cp(t) * MOL


def s_ice(t):
    """The entropy that ice gains from 0 K to t, J/(mol K): the area under C_p/T."""
    return (WATER_DATA.s(t) - WATER_DATA.s(1e-9)) * MOL if t else 0.0


S_KEPT = WATER_DATA.ICE["s0_absolute"].real * MOL                                         # the entropy of ice at 0 K, counted with care
CP_WATER, CP_STEAM = TABLE["H2O(l)"]["Cp"], TABLE["H2O(g)"]["Cp"]
S_ICE, S_MELT, S_WARM = s_ice(ZERO_C), DH_FUS / ZERO_C, CP_WATER * math.log(T0 / ZERO_C)
S_UP = S_ICE + S_MELT + S_WARM                                                            # from ice near 0 K up to water at 25 °C
assert [f"{x:.2f}" for x in (S_ICE, S_MELT, S_WARM, S_UP, s_ice(15), S_KEPT)] == ["37.95", "21.99", "6.59", "66.53", "0.30", "3.41"]
_area = sum((cp_ice(a) / a + cp_ice(a + 1) / (a + 1)) / 2 for a in range(1, 273))         # the same area, added up step by step
assert abs(_area - S_ICE) < 0.03
_atm = R * math.log(1.01325)
S_SPECTRUM = 45.101 * 4.184 + _atm                                                        # vapour at 25 °C and 1 bar, Gordon 1934 in feistel2006
P_VAP = WATER_DATA.p(T0) / 1000                                                           # kPa, the vapour above water at 25 °C (iapws1992)
S_EXPAND, S_CONDENSE = R * math.log(100 / P_VAP), 1000 * DH_VAP / T0
S_DOWN = S_SPECTRUM + S_EXPAND - S_CONDENSE                                               # from the vapour down to water at 25 °C
assert [f"{x:.2f}" for x in (S_SPECTRUM, P_VAP, S_EXPAND, S_CONDENSE, S_DOWN)] == ["188.81", "3.17", "28.70", "147.61", "69.90"]
assert f"{S_DOWN - S_UP:.2f}" == "3.37" and f"{R * math.log(1.5):.2f}" == "3.37"
assert f"{10.6 * MOL:.1f}" == "0.2" and f"{189.3 * MOL:.1f}" == "3.4"                     # Haida and others 1974 in feistel2006
LIME = ((1, "CaO(cr)"), (1, "CO2(g)"), (-1, r"CaCO3(cr, \text{calcite})"))
assert f"{of('S', *LIME):.1f}" == "160.6"


# ----------------------------------------------------------------------------------------------- Gibbs energy, Section 4.5
def gibbs(terms, t=T0):
    """Enthalpy, T times entropy and Gibbs energy of a reaction in kJ/mol, with both changes taken as constant."""
    h, ts = of("dfH", *terms), t * of("S", *terms) / 1000
    return h, ts, h - ts


FORM = ((1, "H2O(l)"), (-1, "H2(g)"), (-0.5, "O2(g)"))
assert [f"{ZERO_C + d:.2f}: {(ZERO_C + d) * S_MELT:.0f} {DH_FUS - (ZERO_C + d) * S_MELT:.0f}" for d in (25, -10)] == ["298.15: 6556 -550", "263.15: 5787 220"]
assert [f"{x:.2f}" for x in gibbs(PACK)] == ["25.69", "32.41", "-6.72"] and f"{of('S', *PACK):.1f}" == "108.7"
assert [f"{x:.2f}" for x in gibbs(FORM)] == ["-285.83", "-48.70", "-237.13"] and f"{of('S', *FORM):.2f}" == "-163.34"
assert f"{of('dfG', *FORM):.2f}" == "-237.13" and f"{of('dfG', *PACK):.2f}" == "-6.69"
S_DAY, S_FREEZE = 8.4e6 / 293.15 / 1000, 40000 / M_WATER * S_MELT / 1000               # kJ/K: a day of food, 40 kg of water
assert (f"{S_DAY:.1f}", f"{S_FREEZE:.1f}", round(40000 / M_WATER, -1)) == ("28.7", "48.8", 2220) and 2 * S_DAY > S_FREEZE
assert [f"{x:.2f}" for x in gibbs(VAPORIZE)] == ["44.01", "35.45", "8.56"] and f"{of('S', *VAPORIZE):.1f}" == "118.9"


# ------------------------------------------------------------------------------------------- four cases, Section 4.6
def turn(terms):
    """The temperature in K where the Gibbs energy of a reaction is zero, with constant enthalpy and entropy changes."""
    return 1000 * of("dfH", *terms) / of("S", *terms)


SPLIT = ((2, "NO2(g)"), (-1, "N2O4(g)"))
PEROXIDE = ((1, "H2O(l)"), (0.5, "O2(g)"), (-1, "H2O2(l)"))
AMMONIA = ((2, "NH3(g)"), (-1, "N2(g)"), (-3, "H2(g)"))
OZONE = ((2, "O3(g)"), (-3, "O2(g)"))
STONE = ((1, r"C(cr, \text{graphite})"), (-1, r"C(cr, \text{diamond})"))
assert [round(turn(r)) for r in (LIME, SPLIT, AMMONIA, PEROXIDE)] == [1110, 325, 464, -1559] and of("S", *OZONE) < 0 < of("dfH", *OZONE)
assert [f"{x:.2f}" for x in (of("dfH", *LIME), of("dfH", *SPLIT), of("dfH", *AMMONIA), of("S", *AMMONIA))] == ["178.32", "57.20", "-92.22", "-198.75"]
assert f"{gibbs(LIME)[2]:.1f}" == "130.4" and f"{gibbs(SPLIT)[2]:.2f}" == "4.78" and f"{of('S', *SPLIT):.1f}" == "175.8"
assert [f"{x:.2f}" for x in gibbs(STONE)] == ["-1.90", "1.00", "-2.90"] and f"{of('dfG', *STONE):.2f}" == "-2.90"
# Gibbs energy of the decomposition of calcite, kJ/mol, against the temperature in K (stern1969, page 15, table A)
STERN = {298.15: 130.4, 400: 114.2, 500: 98.43, 600: 82.92, 700: 67.61, 800: 52.54, 900: 37.63, 1000: 22.90, 1100: 8.360, 1200: -6.063}
T_STERN = 1100 + 100 * STERN[1100] / (STERN[1100] - STERN[1200])
T_JOHNSTON = 898 + ZERO_C                                                              # K, at one atmosphere (emley1913, page 12)
KILN = (1000 + ZERO_C, 1425 + ZERO_C)                                                   # K, inside the kilns (emley1913)
assert (round(T_STERN), round(T_JOHNSTON), round(100 * (1 - turn(LIME) / T_JOHNSTON))) == (1158, 1171, 5)


# ---------------------------------------------------------------------------------------- ice in a flat drawing
STEP = 1.42                 # the step between two neighbours in the drawn layer of ice
R_OXYGEN = 0.42                 # the radius of an oxygen atom


def sites(rings=3):
    """Hexagons in a row, three of them with 14 places. Each place has two or three neighbours, as in a layer of ice."""
    w = STEP * math.sqrt(3) / 2
    out = set()
    for k in range(rings):
        for i in range(6):
            a = math.radians(30 + 60 * i)
            out.add((round(2 * w * k + STEP * math.cos(a), 6), round(STEP * math.sin(a), 6)))
    assert len(out) == 4 * rings + 2
    return sorted(out)


def hydrogens(places, seed=3, up_want=2):
    """The angles of the two hydrogen atoms of each molecule. Each one points along a line of the net, and no line has
    two. The net has room for 26 of the 28, so two molecules point one hydrogen at the reader (None)."""
    rnd = random.Random(seed)
    for _ in range(100000):
        used, out, up = set(), [], 0
        for x, y in places:
            near = {round(math.degrees(math.atan2(q - y, p - x))) % 360: frozenset(((x, y), (p, q)))
                    for p, q in places if 0 < math.hypot(p - x, q - y) < 1.1 * STEP}
            rays = [a for a in (min(near) % 120 + 120 * k for k in range(3)) if near.get(a, 0) not in used]
            rnd.shuffle(rays)
            rays = rays[:2]
            up += 2 - len(rays)
            if not rays or up > up_want:
                break
            used |= {near[a] for a in rays if a in near}
            out.append(sorted(rays) if len(rays) == 2 else [rays[0], None])
        else:
            if up == up_want:
                return out
    raise RuntimeError("no arrangement found")


def in_the_net(c, p, angles):
    """One molecule of the net: hydrogen atoms that point at neighbours, or at the reader."""
    r = 0.62 * R_OXYGEN
    for a in angles:
        if a is not None:
            ch.atom(c, (p[0] + 1.18 * R_OXYGEN * math.cos(math.radians(a)), p[1] + 1.18 * R_OXYGEN * math.sin(math.radians(a))),
                    "H", r=r, show="mark")
    ch.atom(c, p, "O", r=R_OXYGEN, show="mark")
    if None in angles:
        ch.atom(c, p, "H", r=r, show="mark")


# ------------------------------------------------------------------- wrong ideas, problems, summary and notes of the chapter
SLAKE = ((1, "Ca(OH)2(cr)"), (-1, "CaO(cr)"), (-1, "H2O(l)"))
RUST = ((2, "Fe2O3(cr)"), (-4, "Fe(cr)"), (-3, "O2(g)"))
STOVE = ((2, "CO(g)"), (-1, r"C(cr, \text{graphite})"), (-1, "CO2(g)"))


def around(terms, t=T0):
    """What the surroundings gain in J/K when the heat of a reaction goes to them at t."""
    return -1000 * of("dfH", *terms) / t


assert [(f"{of('S', *r):.2f}", f"{around(r):.2f}") for r in (SLAKE, AMMONIA, FORM)] == [
    ("-26.27", "218.58"), ("-198.75", "309.31"), ("-163.34", "958.68")]
assert [f"{x:.1f}" for x in (*gibbs(RUST), of("dfG", *RUST))] == ["-1648.4", "-163.9", "-1484.5", "-1484.4"]
assert [f"{x:.2f}" for x in gibbs(STOVE)] == ["172.47", "52.43", "120.04"] and round(turn(STOVE)) == 981
assert f"{gibbs(AMMONIA)[2]:.2f} {of('dfG', *AMMONIA):.2f}" == "-32.96 -32.90"
assert f"{math.comb(64, 16):.1e}" == "4.9e+14" and [ways(*p) for p in ((4, 4), (6, 3), (3, 5))] == [35, 56, 21]
_dcp = CP_STEAM - CP_WATER                                                               # water that boils, with the change of C_p
_hb, _sb = 1000 * DH_VAP + 75 * _dcp, of("S", *VAPORIZE) + _dcp * math.log(373.15 / T0)
assert (f"{turn(VAPORIZE):.1f}", f"{_hb / 1000:.2f}", f"{_sb:.2f}", f"{_hb / _sb:.1f}") == ("370.1", "40.88", "109.55", "373.2")
assert [f"{100 * math.exp(-1000 * g / R / T0):.2f}" for g in (8.56, gibbs(VAPORIZE)[2])] == ["3.16", "3.17"]   # kPa, vapour above water
_n = 40000 / 24.8                                                                         # mol of air in a room of 40 m³
assert f"{_n * N_A:.1e} {_n * N_A * math.log10(2):.1e} {1e9 * (10 * 0.0248 / N_A) ** (1 / 3):.1f}" == "9.7e+26 2.9e+26 7.4"
WORK_FRIDGE = 100 * (293.15 / 277.15 - 1)                                                 # kJ, the least work for 100 kJ of heat
assert f"{WORK_FRIDGE:.1f} {100 / 293.15 - 100 / 277.15:.4f}" == "5.8 -0.0197"
_hot, _cold = (4180 * math.log(323.15 / t) for t in (353.15, 293.15))
assert (round(_hot), round(_cold), round(_hot + _cold)) == (-371, 407, 36)
_air = -R * (0.21 * math.log(0.21) + 0.79 * math.log(0.79))
assert f"{_air:.2f} {_air * T0 / 1000:.2f}" == "4.27 1.27"
assert [f"{math.comb(n, n // 2) / 2 ** n:.4f}" for n in (4, 16, 64)] == ["0.3750", "0.1964", "0.0993"]


def sheet_of_ice(n):
    """The number of patterns with two atoms near and two far at each molecule of a flat sheet of n by n, without edges.
    The bits of `up` say for the lines between two rows if the atom sits at the lower end."""
    total = 0
    for first in range(2 ** n):
        front = {first: 1}
        for _ in range(n):
            new = {}
            for up, many in front.items():
                for side in range(2 ** n):                                                # the lines inside the row
                    down = 0
                    for i in range(n):
                        near = (up >> i & 1) + (side >> i & 1) + 1 - (side >> (i + 1) % n & 1)
                        if near not in (1, 2):
                            break
                        down |= (near - 1) << i                                           # near = 2 leaves nothing for the line below
                    else:
                        new[down] = new.get(down, 0) + many
            front = new
        total += front.get(first, 0)
    return total


assert (sheet_of_ice(2), sheet_of_ice(4)) == (18, 2970)
assert f"{18 ** 0.25:.2f} {2970 ** (1 / 16):.3f} {(4 / 3) ** 1.5:.3f} {R * 1.5 * math.log(4 / 3):.2f}" == "2.06 1.648 1.540 3.59"

# ------------------------------------------------------------------------------ the data lab: the sum that a reader makes
with (ROOT / "data/P2/iapws-ice-water/extract/ice-heat-capacity.csv").open() as sheet:
    ICE_ROWS = [(float(r["T_K"]), round(float(r["Cp_J_per_mol_K"]), 2)) for r in csv.DictReader(sheet)]    # as printed
ICE_HEIGHTS = [(t, round(cp / t, 4) if t else 0.0) for t, cp in ICE_ROWS]
WIDE_ROWS = [p for p in ICE_HEIGHTS if p[0] % 50 == 0 or p[0] == ZERO_C]


def strips(points, low=0.0, high=ZERO_C):
    """The area under straight lines from point to point, between two of the points."""
    return sum((b - a) * (u + v) / 2 for (a, u), (b, v) in itertools.pairwise(points) if low <= a and b <= high)


SUM_ICE = strips(ICE_HEIGHTS)
assert len(ICE_ROWS) == 29 and len(WIDE_ROWS) == 7
assert f"{strips(WIDE_ROWS):.2f} {SUM_ICE:.2f} {strips(ICE_ROWS):.0f}" == "36.86 37.95 5381"
assert f"{strips([p for p in ICE_HEIGHTS if p[0] % 20 == 0 or p[0] > 260]):.2f}" == "38.04"
assert abs(strips(ICE_HEIGHTS, high=10) - 0.135) < 1e-9 and f"{ICE_ROWS[1][1] / 3:.2f}" == "0.09"
assert f"{SUM_ICE + 6.85 * ICE_HEIGHTS[-1][1]:.1f}" == "38.9"                       # with a last strip of 10 K
LEGS = ((0, 100), (100, 200), (200, ZERO_C))
LEG_HEAT = [strips(ICE_ROWS, *leg) for leg in LEGS]
LEG_ENTROPY = [strips(ICE_HEIGHTS, *leg) for leg in LEGS]
assert [f"{100 * x / sum(LEG_HEAT):.0f}" for x in LEG_HEAT] == ["14", "41", "45"]
assert [f"{100 * x / SUM_ICE:.0f}" for x in LEG_ENTROPY] == ["34", "39", "27"]
GAP = 69.90 - (37.95 + 21.99 + 6.59)
assert f"{GAP:.2f} {100 * GAP / 37.95:.0f} {100 * GAP * ZERO_C / DH_FUS:.0f}" == "3.37 9 15"
assert f"{3.170 * math.exp(GAP / R):.2f} {math.exp(GAP / R):.2f} {1.5 ** 100:.0e}" == "4.75 1.50 4e+17"
assert f"{R * math.log(6):.1f} {0.02 * 37.95:.2f}" == "14.9 0.76" and 12 * MOL < 0.22 < GAP / 15
