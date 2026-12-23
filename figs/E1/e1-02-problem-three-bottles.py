"""E1, Chapter 2, fig:hai-problem-three-bottles. Three invented lists: which bottle does which job?"""

from _e1 import page
from _e1_label import pack

from chb.figlib import FULL, figure

LISTS = {"A": ("Aqua", "Sodium Laureth Sulfate", "Cocamidopropyl", "Betaine", "Sodium Chloride"), "B": ("Aqua", "Cetearyl Alcohol", "Behentrimonium", "Chloride", "Citric Acid"),
         "C": ("Aqua", "Sodium Laureth Sulfate", "Cocamidopropyl Betaine", "Dimethicone", "Guar Hydroxypropyl-", "trimonium Chloride")}


@figure("e1-02-problem-three-bottles", size=(FULL, 1.95), kind="drawing",
        alt="Three bottles. A: Aqua, Sodium Laureth Sulfate, Cocamidopropyl Betaine, Sodium Chloride. B: Aqua, Cetearyl Alcohol, Behentrimonium Chloride, Citric Acid. "
            "C: Aqua, Sodium Laureth Sulfate, Cocamidopropyl Betaine, Dimethicone, Guar Hydroxypropyltrimonium Chloride.")
def bottles(c):
    page(c, FULL, 1.95)
    for k, (name, lines) in enumerate(LISTS.items()):
        pack(c, 0.15 + 4.42 * k, 0.15, 4.2, 4.4, name, lines, kind="bottle", colour="#475569")
