"""I2, Chapter 12: the numbers of the chapter. Water exchange (data/I2/water-exchange), the needle of 1893 (data/I2/werner-1893), the times of
other exchanges, the crystal field on the way from six neighbours to five, and the card game. Nothing is drawn here."""

import math

R, T = 8.314462618, 298.15
KB, PLANCK = 1.380649e-23, 6.62607015e-34
DAY, YEAR = 86400.0, 365.25 * 86400.0
CM = 11.9627e-3                       # kJ/mol for 1 cm^-1

# ion: (charge, d electrons, constant in 1/s, sign). Printed as a constant (arXiv 2304.03381) or as a mean stay (Helm and Merbach 2019)
WATER = {"Cu2+": (2, 9, 5.7e9, "="), "Cr2+": (2, 4, 1.2e8, ">"), "Mn2+": (2, 5, 2.1e7, "="), "Fe2+": (2, 6, 4.4e6, "="), "Co2+": (2, 7, 3.2e6, "="),
         "Ni2+": (2, 8, 3.2e4, "="), "V3+": (3, 2, 5.0e2, "="), "Fe3+": (3, 5, 1.6e2, "="), "V2+": (2, 3, 1 / 0.011, "="), "Al3+": (3, 0, 1.0, "~"),
         "Cr3+": (3, 3, 2.4e-6, "="), "Rh3+": (3, 6, 1 / (15 * YEAR), "="), "Ir3+": (3, 6, 1 / (300 * YEAR), "=")}
NINE = ("Cu2+", "Mn2+", "Fe2+", "Co2+", "Ni2+", "V3+", "Fe3+", "V2+", "Cr3+")

# The green bromide in 500 litres: minutes and conductivity (Werner and Miolati 1893, p. 46)
NEEDLE = ((0, 190.6), (5, 288.0), (10, 325.5), (15, 340.7), (20, 347.8), (40, 363.5))
END = 379.6

# The gap in cm^-1 (data/I2/gaps)
GAPS = {"Cr3+": 17400, "V2+": 12600, "Ni2+": 8500, "Fe2+": 10400, "Co2+": 9300, "Cu2+": 12400, "V3+": 18900, "[Co(NH3)6]3+": 22900}


def name(ion):
    """'Cr3+' as a formula for a label."""
    return rf"\ce{{{ion[:-2]}^{{{ion[-2:]}}}}}"


def stay(ion):
    return 1 / WATER[ion][2]


def barrier(k, temp=T):
    """The height of the barrier in kJ/mol after Eyring."""
    return R * temp * math.log(KB * temp / (PLANCK * k)) / 1000


def left(v):
    """The part of the way that is still to go."""
    return (END - v) / (END - NEEDLE[0][1])


# --- the crystal field, in Dq, a tenth of the gap ---------------------------------------------------------------------------------------
# One ligand on an axis moves the five orbitals (along the axis: z2; across: x2-y2, xy; one of each: xz, yz). The two parts of the field of one
# ligand are a share that falls slowly with the distance and one that falls fast. Six ligands leave only the second. For five one has to say how
# large the first is; the usual tables take this share.
FAST, SLOW = 2 / 7, 12 / 7


def one():
    """The energies (z2, x2-y2, xy, xz, yz) for one ligand on the z axis."""
    return tuple(FAST * a + SLOW * b for a, b in zip((6, 1, 1, -4, -4), (2, -2, -2, 1, 1)))


def plane():
    """Four ligands on x, -x, y, -y."""
    # the octahedron is this plane and two ligands on z; the plane is what is missing
    return tuple(o - 2 * z for o, z in zip((6, 6, -4, -4, -4), one()))


OCTAHEDRON = (6.0, 6.0, -4.0, -4.0, -4.0)
PYRAMID = tuple(p + z for p, z in zip(plane(), one()))


def fill(n, low=False):
    """How many electrons are in (z2, x2-y2, xy, xz, yz) with six neighbours."""
    if low:
        t, e = min(n, 6), max(0, n - 6)
    else:
        t = min(n, 3) + max(0, min(n - 5, 3))
        e = min(max(0, n - 3), 2) + max(0, n - 8)
    return t, e


def sum_six(n, low=False):
    t, e = fill(n, low)
    return -4 * t + 6 * e


def sum_five(n, low=False):
    """The lowest sum with five neighbours and the same number of single electrons."""
    levels = sorted(PYRAMID)
    if low:
        t, e = fill(n, low)
        occ = [0] * 5
        for k in range(t):
            occ[k % 3] += 1
        for k in range(e):
            occ[3 + k % 2] += 1
    else:
        occ = [1 if k < n else 0 for k in range(5)]
        for k in range(n - 5):
            occ[k] += 1
    return sum(a * b for a, b in zip(occ, levels))


def loss(n, low=False):
    """What the field loses from six to five, in Dq. Positive: the way costs."""
    return sum_five(n, low) - sum_six(n, low)


def loss_kj(ion, low=False, d=None):
    n = WATER[ion][1] if d is None else d
    return loss(n, low) * GAPS[ion] / 10 * CM


# --- the card game ----------------------------------------------------------------------------------------------------------------------
P_FAST, P_SLOW = 1.0, 1 / 36          # chance that a turn changes a card


def marked(turns, p):
    """The mean number of marked cards of six that are left after so many turns."""
    return 6 * (1 - p / 6) ** turns


def spread(turns, p):
    """The chances to have 0 to 6 marked cards after so many turns."""
    now = [0.0] * 6 + [1.0]
    for _ in range(turns):
        new = [0.0] * 7
        for m, q in enumerate(now):
            go = p * m / 6
            new[m] += q * (1 - go)
            if m:
                new[m - 1] += q * go
        now = new
    return now


assert abs(barrier(2.4e-6) - 105.1) < 0.1 and abs(barrier(5.7e9) - 17.3) < 0.1
assert [round(v, 2) for v in PYRAMID] == [0.86, 9.14, -0.86, -4.57, -4.57]
assert [round(loss(n), 2) for n in range(11)] == [0, -0.57, -1.14, 2.0, -3.14, 0, -0.57, -1.14, 2.0, -3.14, 0]
assert [round(loss(n, True), 2) for n in (4, 5, 6, 7)] == [1.43, 0.86, 4.0, -1.14]
assert all(abs(sum(m * q for m, q in enumerate(spread(t, p))) - marked(t, p)) < 1e-9 for t in (5, 20, 40) for p in (P_FAST, P_SLOW))
