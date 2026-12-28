"""Table E of P10: how photons get through water and lead. Chapters 4, 10 and 13 take the values from here and copy no table.

    MU["lead"][661.7]                 0.1102, in cm²/g
    half("water", 511)                7.22, in cm
    share("lead", 661.7, 1.0)         0.286, the share of a narrow beam behind 1.0 cm

The single values were asked from the database XCOM of the National Institute of Standards and Technology on 28 December 2026 (nistxcom2026). The
institute keeps its rights, so this file has only the values that the figures of this volume print or draw a line through, each with its source.
The density of lead and the values below and above the step at 88 keV are from hubbell2004.
"""

import math

RHO = {"water": 1.00, "lead": 11.35}                                    # g/cm³
MU = {                                                                  # cm²/g, narrow beam; energies in keV
    "water": {140.5: 0.1537, 511.0: 0.09598, 661.7: 0.08576, 1461.0: 0.05833},
    "lead": {140.5: 2.369, 511.0: 0.1562, 661.7: 0.1102, 1461.0: 0.05301},
}
WHO = {140.5: "technetium-99m", 511.0: "a positron at its end", 661.7: "caesium-137", 1461.0: "potassium-40"}


def half(material, energy):
    """The half-value layer in cm."""
    return math.log(2) / (MU[material][energy] * RHO[material])


def share(material, energy, x):
    """The share of a narrow beam that passes x cm without any event."""
    return math.exp(-MU[material][energy] * RHO[material] * x)


assert [round(half("water", e), 1) for e in WHO] == [4.5, 7.2, 8.1, 11.9]
assert [round(10 * half("lead", e), 2) for e in WHO] == [0.26, 3.91, 5.54, 11.52]
assert round(share("lead", 661.7, 1), 2) == 0.29 and round(100 * share("lead", 661.7, 5), 2) == 0.19
