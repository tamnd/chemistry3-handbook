"""E1, Chapter 7, fig:bak-acids-of-the-kitchen. Acids for baking, how much baking soda each one uses up, and when."""

from _e1_07 import M, page

from chb.figlib import FULL, figure
from chb.figlib.table import Table

H = 2.67
citric, tartar = 100 * 3 * M["NaHCO3"] / M["citric acid"], 100 * M["NaHCO3"] / M["KC4H5O6"]
lactic = 100 * M["NaHCO3"] / (3 * 12.011 + 6 * 1.008 + 3 * 15.999)    # C3H6O3, one hydrogen ion for each molecule
assert round(lactic) == 93
assert round(citric) == 131 and round(tartar) == 45                 # the table of wikipediabakingpowder2026 has 45 too
ROWS = [["lactic acid", "sour milk, yogurt", f"{lactic:.0f} g", "at once"],
        ["citric acid", "lemon juice, or as a powder", f"{citric:.0f} g", "at once"],
        ["cream of tartar", "wine; some powders", f"{tartar:.0f} g", "at once"],
        ["monocalcium phosphate", "many powders", "80 g", "two thirds at once"],
        ["sodium pyrophosphate", "many powders", "72 g", "by its grade"],
        ["sodium aluminium sulfate", "many powders", "104 g", "in the heat"]]


@figure("e1-07-acids-of-the-kitchen", size=(FULL, H), kind="graph",
        alt="A table of six acids. For each one: where it is found, how many grams of baking soda 100 g of it use up, and when it makes gas. Lactic acid 93 g, citric "
            "acid 131 g, cream of tartar 45 g, monocalcium phosphate 80 g, sodium pyrophosphate 72 g, sodium aluminium sulfate 104 g.")
def acids(c):
    page(c, FULL, H, 0.26)
    Table(c, ROWS, head=["acid", "where", "100 g use up", "gas comes"], widths=(4.0, 4.15, 2.3, 2.75), height=0.8, at=(0.03, 6.75), align=("left", "left", "right", "left"), pad=0.12)
    c.text((0.15, 0.55), "In sour milk nobody knows how much acid there is. In a powder somebody has weighed it.", pos="right", gap=0, color="mutedtext")
