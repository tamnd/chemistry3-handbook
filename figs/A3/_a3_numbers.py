"""The shared numbers of A3: Tables A, B, C, D, F, H and K of Section 3.2 of docs/plan/volumes/A3.md, with their sources
there, and what follows from them. A figure takes its number from here, so that a corrected value changes on every page.
Correct a number here and in the plan in the same pull request, and say from which source.

Run the file by itself: it computes each table again and compares it with the plan.
"""

import math

# Table C: lines in air, in nm (sansonetti2005 and the database of NIST)
MERCURY = (435.833, 546.074, 576.960, 579.066)
SODIUM = (588.995, 589.592)
ZINC = 213.856                           # Method 200.7, the source of Table D

# Table B: the box. The distance of two slits in nm, the length and the slit in mm
SPACING, LENGTH, SLIT = 2000.0, 300.0, 0.5

# Table D: the line in nm and the limit in micrograms in a litre that the authors of Method 200.7 found
PLASMA = {"Mn": (257.610, 1.4), "Zn": (213.856, 1.8), "Cu": (324.754, 5.4), "Fe": (259.940, 6.2), "Ni": (231.604, 15), "Na": (588.995, 29),
          "Mg": (279.079, 30), "Ca": (315.887, 30)}

# Table H: quinine in tonic water, mg/L, five groups and two drinks (10.3390/mps8010005)
QUININE = {"A": (61.76, 60.23, 64.67, 68.78, 67.57), "B": (60.48, 65.52, 63.19, 66.09, 67.21)}

H, C, KB, NA, R, F = 6.62607015e-34, 299792458.0, 1.380649e-23, 6.02214076e23, 8.314462618, 96485.33212


def value(share):
    """Table A: the value from 0 to 255 that a file in the space sRGB has for a share of the light from 0 to 1."""
    return 255 * (12.92 * share if share <= 0.0031308 else 1.055 * share ** (1 / 2.4) - 0.055)


def share(number):
    """Table A the other way: the share of the light for a value from 0 to 255."""
    v = number / 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def place(wavelength, length=LENGTH, spacing=SPACING):
    """Table B: where a wavelength in nm stands on the scale of the box, in mm."""
    s = wavelength / spacing
    return length * s / math.sqrt(1 - s * s)


def wavelength(x, length=LENGTH, spacing=SPACING):
    """The wavelength in nm at the place x in mm."""
    return spacing * x / math.hypot(x, length)


def per_mm(nm, length=LENGTH, spacing=SPACING):
    """How many nm lie on 1 mm of the scale at this wavelength."""
    x = place(nm, length, spacing)
    return spacing * length ** 2 / math.hypot(x, length) ** 3


def excited(nm, kelvin, ratio=3):
    """Table F: atoms in the upper level for one atom in the ground level, for a line in nm and the ratio of the numbers of
    states. b / (1 + b) of the answer b is the share of these atoms that are excited."""
    return ratio * math.exp(-H * C / (nm * 1e-9 * KB * kelvin))


def nernst(celsius=25.0, charge=1):
    """Table K: the volts, in mV, for a factor of ten in the concentration."""
    return 1000 * R * (celsius + 273.15) * math.log(10) / (charge * F)


def check():
    """Each table of the plan again. A wrong number stops here."""
    assert [round(value(s)) for s in (1 / 8, 1 / 4, 1 / 2, 3 / 4, 1)] == [99, 137, 188, 225, 255]
    assert round(share(128), 3) == 0.216 and round(share(200) / share(100), 1) == 4.5
    for nm, x, slope in ((435.8, 67.0, 6.2), (450, 69.3, 6.2), (546.1, 85.2, 5.9), (589.3, 92.5, 5.8), (650, 103.1, 5.6)):
        assert (round(place(nm), 1), round(per_mm(nm), 1)) == (x, slope), nm
        assert abs(wavelength(place(nm)) - nm) < 1e-9
    assert round(SLIT * per_mm(546.1), 1) == 3.0 and round(0.2 * per_mm(546.1), 1) == 1.2
    for kelvin, na, zn in ((2000, 1.5e-5, 7e-15), (2250, 5.8e-5, 3e-13), (2500, 1.7e-4, 6e-12), (7000, 0.092, 2e-4)):
        assert float(f"{excited(589.2, kelvin):.1e}") == na, (kelvin, excited(589.2, kelvin))
        assert float(f"{excited(ZINC, kelvin):.0e}") == zn, (kelvin, excited(ZINC, kelvin))
    assert [round(sum(v) / 5, 1) for v in QUININE.values()] == [64.6, 64.5]
    assert (round(nernst(), 2), round(nernst(37), 2), round(nernst(charge=2), 2)) == (59.16, 61.54, 29.58)
    return "the tables of the plan agree"


if __name__ == "__main__":
    print(check())
