"""Q2, Chapter 2, fig:lev-choice. A first choice for five tasks. Data: data/Q2/methods-15."""
from _q2_02 import FULL, HYBRID, INK, SLOPE, WAVE, figure, page, printed
from _q2_02_shop import clock, shop, two


@figure("q2-02-choice-table", size=(FULL, 1.9), kind="drawing",
        alt="A table with five tasks. For a structure a functional with D4 in def2-SVP or def2-TZVP, for a reaction energy B3LYP-D4 in def2-TZVP, for a pass a hybrid, for two molecules that touch a method with the far pull "
            "and a set with wide functions, for a metal with a half filled d shell first the question whether one determinant is allowed.")
def choice(c):
    page(c, FULL, 1.9)
    b = shop()
    slope, hybrid, far = b["PBE", "def2-tzvp"], b["B3LYP-D4", "def2-tzvp"], b["wB97X-V", "def2-tzvp"]
    body = [("a structure", "PBE-D4, def2-SVP to def2-TZVP", "see Chapter 4", clock(slope["ethanol"])),
            ("a reaction energy", "B3LYP-D4/def2-TZVP", two(hybrid["size"]) + " kJ/mol", clock(hybrid["ethanol"])),
            ("a pass", "a hybrid in def2-TZVP", "see Chapter 5", clock(hybrid["ethanol"])),
            ("two molecules that touch", "with the far pull and wide functions", "see Chapter 3", clock(far["ethanol"])),
            ("a metal, d shell half full", "is one determinant allowed?", "unknown", "unknown")]
    printed(c, 0.05, 4.7, (4.15, 5.35, 2.05, 1.8), ("task", "first choice", "our error", "ethanol"), body, step=0.76, colours=(SLOPE, HYBRID, HYBRID, WAVE, INK), left=(0, 1))
