"""Shared by the figures of P1, Section 11.6: the angles down two columns of the table, and the trick with one number.

All angles are experimental geometries of the NIST collection (CCCBDB, Release 22). Stibane, SbH3, and tellane, H2Te, are
typed here: the volume has no records of them. The others are compared with the records in `p1-11-group-15-16-angles.py`.
"""

from _p1_11b import fit, two_pairs

# (row of the table, hydride of group 15, its angle, hydride of group 16, its angle)
PERIODS = [(2, "NH_3", 106.67, "H_2O", 104.48), (3, "PH_3", 93.345, "H_2S", 92.11), (4, "AsH_3", 92.08, "H_2Se", 90.9),
           (5, "SbH_3", 91.557, "H_2Te", 90.26)]
PUSH = {row[1]: fit(row[2]) for row in PERIODS}                          # the push w of the lone pair, from group 15
FORECAST = {row[3]: two_pairs(PUSH[row[1]]) for row in PERIODS}          # the angle in group 16 that follows from it
MEASURED = {row[3]: row[4] for row in PERIODS}

# The numbers of the text.
assert [round(PUSH[k], 2) for k in ("NH_3", "PH_3", "AsH_3", "SbH_3")] == [1.25, 2.86, 3.07, 3.16]
assert [round(FORECAST[k], 1) for k in ("H_2O", "H_2S", "H_2Se", "H_2Te")] == [104.4, 87.7, 86.6, 86.1]
assert round(MEASURED["H_2O"] - FORECAST["H_2O"], 1) == 0.1
assert all(4.1 < MEASURED[k] - FORECAST[k] < 4.4 for k in ("H_2S", "H_2Se", "H_2Te"))
assert round(two_pairs(fit(93.345, 2), 2), 1) == 87.0                    # the score 1/r^2 misses as well
