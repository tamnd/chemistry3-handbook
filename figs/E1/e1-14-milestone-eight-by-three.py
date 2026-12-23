"""E1, Chapter 14, fig:day-eight-by-three. Three invented packs, eight names on each, and one job for each name."""

from _e1 import page
from _e1_14 import box, say

from chb.figlib import FULL, figure, tint

PACKS = (("Laundry powder", "#1D4ED8", (("Sodium Carbonate", "takes calcium away"), ("Zeolite", "a cage for calcium"), ("Anionic Surfactant", "loosens fat"), ("Nonionic Surfactant", "the same, no charge"),
                                        ("Enzymes", "cut large molecules"), ("Bleach", "takes colour away"), ("Brightener", "gives blue light"), ("Perfume", "smells"))),
         ("Toothpaste", "#0F6868", (("Aqua", "makes it soft"), ("Hydrated Silica", "rubs"), ("Sorbitol", "keeps it from drying"), ("Sodium Lauryl Sulfate", "foams, spreads"),
                                    ("Cellulose Gum", "makes it stand up"), ("Sodium Fluoride", "helps the enamel"), ("Aroma", "tastes of mint"), ("CI 77891", "makes it white"))),
         ("Shampoo", "#B45309", (("Aqua", "carries the rest"), ("Sodium Laureth Sulfate", "washes"), ("Cocamidopropyl Betaine", "helps to wash"), ("Sodium Chloride", "makes it thick"),
                                 ("Citric Acid", "sets the pH"), ("Glycerin", "holds water"), ("Sodium Benzoate", "stops microbes"), ("Parfum", "smells"))))


@figure("e1-14-milestone-eight-by-three", size=(FULL, 3.55), kind="graph",
        alt="Three columns for a laundry powder, a toothpaste and a shampoo, each with eight names and their jobs. For example sodium carbonate takes calcium away, hydrated silica rubs, sodium chloride "
            "makes the shampoo thick, sodium benzoate stops microbes, and perfume smells.")
def eight(c):
    page(c, FULL, 3.55)
    for k, (pack, colour, rows) in enumerate(PACKS):
        x = 0.05 + 4.5 * k
        box(c, x, 0.1, x + 4.36, 8.95, fill="white", colour=colour, width=1.1)
        box(c, x, 8.3, x + 4.36, 8.95, fill=colour, colour=colour, width=1.1)
        say(c, x + 2.18, 8.62, pack, "white")
        for n, (name, job) in enumerate(rows):
            y = 7.96 - 1.0 * n
            if n % 2 == 0:
                box(c, x + 0.06, y - 0.73, x + 4.3, y + 0.29, fill=tint(colour, 0.93), colour="white", width=0.1)
            say(c, x + 0.15, y, f"{n + 1}  {name}", colour, "right")
            say(c, x + 0.5, y - 0.44, job, pos="right")
