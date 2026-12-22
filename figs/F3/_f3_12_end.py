"""The numbers of the problems and of the summary of F3, Chapter 12. Each number that the text gives is checked here with an `assert`.
Masses and shares of isotopes from refs/nistisotopes2015.yaml, atomic weights from elements.yaml, rivers from data/F3/usgs-rivers-2000."""

import math

from _f3_12 import H1, H2, KHP, R_STANDARD, STEP, WEIGHT, delta_of, ends, molar_mass, share, value_and_u, weight
from _f3_12_rivers import BY, MEANS, STATIONS, mean, spread

BORON = (10.0129370, 11.0093054)
LITHIUM = (6.01512289, 7.01600344)
THALLIUM = (202.9723446, 204.9744278)
NA = 6.02214076e23


def heavy_share(a_r, pair):
    return (a_r - pair[0]) / (pair[1] - pair[0])


# boron, 20 light atoms in 100
assert f"{0.2 * BORON[0] + 0.8 * BORON[1]:.2f}" == "10.81" and WEIGHT["B"]["interval"] == ["10.806", "10.821"]
# lithium at the two ends
assert [f"{heavy_share(a, LITHIUM):.3f}" for a in ends("Li")] == ["0.922", "0.981"]
# a water with the atomic weight 1.007970
assert f"{1e6 * (1.007970 - H1) / (H2 - H1):.0f}" == "144" and f"{delta_of(1.007970):.0f}" == "-75"
assert f"{0.0000005 / STEP * 0.001 * 1000:.1f}" == "3.2"
# water
W = molar_mass({"H": 2, "O": 1})
U_H, U_O = value_and_u("H")[1], value_and_u("O")[1]
assert (f"{W[0]:.4f}", f"{W[1]:.5f}") == ("18.0153", "0.00026") and f"{2 * U_H:.5f}" == "0.00016" and f"{U_O:.5f}" == "0.00021"
assert f"{math.hypot(2 ** 0.5 * U_H, U_O):.5f}" == "0.00024"
# from which mass on the table is the weaker part, on a scale with a step of 1 g
SALT, LEAD_OXIDE = molar_mass({"Na": 1, "Cl": 1}), molar_mass({"Pb": 1, "O": 1})
U_SCALE = 1 / 12 ** 0.5
assert f"{SALT[1]:.4f}" == "0.0032" and 5200 < U_SCALE * SALT[0] / SALT[1] < 5400
assert 123 < U_SCALE * LEAD_OXIDE[0] / LEAD_OXIDE[1] < 125
# the acid of the titration with the entries of 1999 for H, C and O (refs/usgsranges2002.yaml) and the potassium of today
OLD = 8 * 12.0107 + 5 * 1.00794 + 39.0983 + 4 * 15.9994
assert f"{OLD:.4f}" == "204.2212" and f"{OLD / KHP[0] - 1:.1e}" in ("3.1e-06", "3.0e-06")
U_OLD = math.sqrt((8 * 0.0008) ** 2 + (5 * 0.00007) ** 2 + (4 * 0.0003) ** 2)
assert f"{U_OLD:.4f}" == "0.0065"
# the bend of the line from delta to atomic weight
assert f"{1e6 * (1 - (weight(1000) - weight(0)) / ((H2 - H1) * R_STANDARD / (1 + R_STANDARD) ** 2)):.0f}" == "156"
# a thousand molecules, and a glass of 200 g
X = share(0)
assert f"{2000 * X:.2f}" == "0.31" and f"{(1 - X) ** 2000:.2f}" == "0.73" and f"{1 / (2 * X):.0f}" == "3211"
GLASS = 200 / W[0] * NA
assert f"{GLASS:.1e}" == "6.7e+24" and f"{2 * X * GLASS:.1e}" == "2.1e+21" and f"{X * X * GLASS:.1e}" == "1.6e+17"
# the heavy water in a kilogram of water from Alaska and from Florida
MOL_H = 2 * 1000 / W[0]
D2O = 2 * H2 + 15.9994
HEAVY_WATER = [MOL_H * share(d) / 2 * D2O for d in (-167.6, 0.6)]
assert f"{MOL_H:.1f}" == "111.0" and [f"{m:.3f}" for m in HEAVY_WATER] == ["0.144", "0.173"]
# weighing an atomic weight to a part in a thousand: how sure is the share?
R_WEIGHING = 0.001
U_SHARE = {"Li": R_WEIGHING * 6.94 / (LITHIUM[1] - LITHIUM[0]), "Tl": R_WEIGHING * 204.38 / (THALLIUM[1] - THALLIUM[0])}
assert (f"{U_SHARE['Li']:.3f}", f"{U_SHARE['Tl']:.2f}") == ("0.007", "0.10")
assert f"{0.01 * (THALLIUM[1] - THALLIUM[0]) / 204.38:.1e}" == "9.8e-05"
# lithium carbonate at the two ends
LI2CO3 = [2 * a + 12.0106 + 3 * 15.9994 for a in ends("Li")]
assert [f"{m:.2f}" for m in LI2CO3] == ["73.88", "74.00"] and f"{100 * (LI2CO3[1] / LI2CO3[0] - 1):.2f}" == "0.16"
assert [f"{2000 / m:.2f}" for m in LI2CO3] == ["27.07", "27.03"]
# lead and thallium
assert WEIGHT["Tl"]["interval"] == ["204.382", "204.385"]
assert [f"{100 * heavy_share(a, THALLIUM):.2f}" for a in ends("Tl")] == ["70.41", "70.56"]
# the bottle between juice and tap
PART_TAP = (16.2 - 2.0) / (16.2 + 16.8)
assert f"{PART_TAP:.2f}" == "0.43"
# the rivers of eight states
STATES = {"Florida": "FL", "Ohio": "OH", "Michigan": "MI", "California": "CA", "Nevada": "NV", "Colorado": "CO", "Montana": "MT", "Alaska": "AK"}
PLACES = {n: sorted(m for s, m in MEANS.items() if STATIONS[s]["state"] == k) for n, k in STATES.items()}
BOTTLE = -125.0
assert {n: (len(v), round(v[0]), round(v[-1])) for n, v in PLACES.items()} == {
    "Florida": (5, -19, 1), "Ohio": (5, -54, -44), "Michigan": (7, -86, -53), "California": (24, -115, -27), "Nevada": (10, -120, -83),
    "Colorado": (10, -129, -97), "Montana": (12, -137, -117), "Alaska": (10, -168, -113)}
SPREAD = mean([spread([h for _, h, _ in rows if not math.isnan(h)]) for rows in BY.values() if len(rows) >= 8])
assert f"{SPREAD:.0f}" == "6" and sum(len(v) for v in PLACES.values()) == 83

__all__ = ["BORON", "BOTTLE", "LITHIUM", "PLACES", "R_WEIGHING", "THALLIUM", "U_SHARE", "heavy_share"]
