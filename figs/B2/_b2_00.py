"""Shared by the figures of the front and back matter of B2: the chapters, what each one uses, the three ways through the book, and one spoon of glucose."""

from _b2_numbers import DAY, FUELS, GLUCOSE_G, yield_of_glucose

W = 13.35                                # the width that a figure fills, in centimetres (the page is 13.46)
BLUE, VIOLET, TEAL, OCHRE = "#1E3A8A", "#86198F", "#0F6868", "#B45309"

PARTS = [("The accounts of energy", (1, 2, 3, 4)), ("Taking food apart", (5, 6, 7, 8, 9)), ("Two membranes with a voltage", (10, 11, 12)), ("Who opens the gates", (13, 14))]
TITLES = {1: "A Calorie on the Table", 2: "Free Energy in a Cell", 3: "ATP", 4: "Electron Carriers", 5: "Glycolysis", 6: "Fermentation", 7: "The Citric Acid Cycle",
          8: "Fats and Ketones", 9: "Nitrogen", 10: "The Respiratory Chain", 11: "Mitchell and the Turning Enzyme", 12: "Photosynthesis", 13: "Traffic Lights", 14: "The Whole Body"}
assert [n for _, chapters in PARTS for n in chapters] == list(range(1, 15)) == sorted(TITLES)

# docs/plan/volumes/B2.md, Section 3.1: what a chapter uses, and the three ways through the volume.
USES = {2: (1,), 3: (2,), 4: (3,), 5: (4,), 6: (5,), 7: (5,), 8: (7,), 9: (7,), 10: (4, 7), 11: (10,), 12: (4, 11), 13: (5,), 14: (8, 9, 13)}
PATHS = [("all", set(range(1, 15))), ("milestone", {2, 3, 4, 5, 7, 10, 11}), ("plant", {2, 3, 4, 5, 10, 11, 12, 13})]
LENT = {"milestone": {1}, "plant": {1, 7}}                  # Chapter 2 can be read without Chapter 1, and for the plant the summary of Chapter 7 is enough
for _name, _path in PATHS:
    for _n in _path:
        assert set(USES.get(_n, ())) - _path <= LENT.get(_name, set()), (_name, _n)

# One spoon: 5.0 g of glucose, burned to CO2 and water. ATP is counted at about 30 for one glucose, and one mole of it at 50 kJ in the water of a cell.
SPOON = 5.0
MOL = SPOON / FUELS["glucose"][1]
ATP_PER_GLUCOSE, ATP_PRICE, ATP_MASS = 30, 50.0, 507.2
OXYGEN, CO2, WATER = 6 * MOL * 31.998, 6 * MOL * 44.009, 6 * MOL * 18.015
HEAT, WORK = MOL * FUELS["glucose"][0], -MOL * GLUCOSE_G
ATP = MOL * ATP_PER_GLUCOSE
KEPT = ATP * ATP_PRICE
MINUTES = HEAT / (DAY / 86400) / 60
assert (round(OXYGEN, 1), round(CO2, 1), round(WATER, 1), round(HEAT), round(WORK)) == (5.3, 7.3, 3.0, 78, 80)
assert abs(SPOON + OXYGEN - CO2 - WATER) < 0.01
assert (round(ATP, 2), round(ATP * ATP_MASS, -1), round(KEPT), round(MINUTES)) == (0.83, 420, 42, 11)
assert (round(6 * MOL * 6.022, 1), round(24 * MOL * 6.022, 1), round(112 * MOL, 1)) == (1.0, 4.0, 3.1)      # carbon atoms and electrons in 10^23, H+ in mol
assert 24 < yield_of_glucose(small_costs=True, leak=0.3) < ATP_PER_GLUCOSE < yield_of_glucose() < 35

__all__ = ["BLUE", "OCHRE", "PARTS", "PATHS", "TEAL", "TITLES", "USES", "VIOLET", "W"]
