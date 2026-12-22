"""Shared by the figures of P1, Section 11.5: the 40 molecules of the test, with the forecast of the groups and the
measured values. Each row: name, groups, lone pairs, the ideal angle, the measured angle, the dipole moment in debye."""

# The angle is the one that the sheet asks for. The records of structures/ have the angles (p1-11-forty-misses.py compares
# them), only ethanol is typed from the NIST page, because its record is a calculated one. The dipole moments are those of
# NSRDS-NBS 10, but H2Se and H2O2 are from the NIST page, and so are the zeros of the three molecules that the report lacks.
T = 109.47
FORTY = [
    ("BeCl_2", 2, 0, 180, 180.0, 0), ("CO_2", 2, 0, 180, 180.0, 0), ("CS_2", 2, 0, 180, 180.0, 0), ("C_2H_2", 2, 0, 180, 180.0, 0),
    ("COS", 2, 0, 180, 180.0, 0.712), ("N_2O", 2, 0, 180, 180.0, 0.167), ("HCN", 2, 0, 180, 180.0, 2.98),
    ("BF_3", 3, 0, 120, 120.0, 0), ("SO_3", 3, 0, 120, 120.0, 0), ("C_2H_4", 3, 0, 120, 117.6, 0), ("C_6H_6", 3, 0, 120, 120.0, 0),
    ("H_2CO", 3, 0, 120, 116.1, 2.33), ("SO_2", 3, 1, 120, 119.5, 1.63), ("O_3", 3, 1, 120, 116.8, 0.53),
    ("NO_2", 3, 1, 120, 134.1, 0.316),                                                    # the third group is one electron
    ("CH_4", 4, 0, T, 109.5, 0), ("SiH_4", 4, 0, T, 109.5, 0), ("CCl_4", 4, 0, T, 109.5, 0), ("C_2H_6", 4, 0, T, 108.0, 0),
    ("CH_3Cl", 4, 0, T, 108.2, 1.87), ("CH_2Cl_2", 4, 0, T, 112.2, 1.60), ("CHCl_3", 4, 0, T, 110.9, 1.01),
    ("CH_3OH", 4, 2, T, 108.9, 1.70), ("C_2H_5OH", 4, 2, T, 105.4, 1.69),
    ("NH_3", 4, 1, T, 106.7, 1.47), ("PH_3", 4, 1, T, 93.3, 0.58), ("AsH_3", 4, 1, T, 92.1, 0.20), ("NF_3", 4, 1, T, 102.4, 0.235),
    ("PF_3", 4, 1, T, 97.7, 1.03),
    ("H_2O", 4, 2, T, 104.5, 1.85), ("H_2S", 4, 2, T, 92.1, 0.97), ("H_2Se", 4, 2, T, 90.9, 0.627), ("H_2O_2", 4, 2, T, 100.0, 1.77),
    ("PF_5", 5, 0, 120, 120.0, 0), ("SF_4", 5, 1, 120, 101.6, 0.632), ("ClF_3", 5, 2, 90, 87.5, 0.6), ("XeF_2", 5, 3, 180, 180.0, 0),
    ("SF_6", 6, 0, 90, 90.0, 0), ("BrF_5", 6, 1, 90, 84.8, 1.51), ("XeF_4", 6, 2, 90, 90.0, 0),
]
MISS = {row[0]: row[4] - row[3] for row in FORTY}
FAR = [name for name, miss in MISS.items() if abs(miss) > 6]

# The counts of the text.
assert len(FORTY) == 40 and len(MISS) == 40
assert sum(row[5] == 0 for row in FORTY) == 16 and sum(row[5] > 0 for row in FORTY) == 24
assert sorted(FAR) == sorted(["NO_2", "PH_3", "AsH_3", "NF_3", "PF_3", "H_2S", "H_2Se", "H_2O_2", "SF_4"])
assert sum(abs(miss) <= 3 for miss in MISS.values()) == 26
# A lone pair closes the angle, a single electron opens it, and nothing else has a large effect.
assert all(miss < 0 for name, miss in MISS.items() if name not in ("NO_2", "XeF_2", "XeF_4") and dict((r[0], r[2]) for r in FORTY)[name])


def stack(c, values, width, step, size=1.0, highlight=()):
    """A histogram of names: each molecule is its formula, in the column of its value. Returns the heights."""
    height = {}
    for name, value in values:
        k = round(value / width)
        y = height.get(k, 0)
        c.label((k * width, (y + 0.5) * step), r"\mathrm{" + name + "}", pos="center",
                color="accent" if name in highlight else "ink")
        height[k] = y + 1
    return height
