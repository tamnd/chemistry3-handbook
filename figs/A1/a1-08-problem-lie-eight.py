"""A1, Chapter 8, fig:rdx-lie. A page from a notebook, with one wrong line. The readings are invented."""

from _a1_08 import STRUT, ce, page, sheet

from chb.figlib import FULL, figure

H = 2.95
MASS, MOLAR, VOLUME = 0.2451, 294.18, 49.87
SALT = 1000 * MASS / MOLAR                             # mmol
assert f"{SALT:.4f}" == "0.8332" and f"{2 * SALT:.3f}" == "1.666" and f"{2 * SALT / VOLUME:.4f}" == "0.0334" and f"{6 * SALT / VOLUME:.4f}" == "0.1002"
LINES = (("weighed in", f"{MASS} g"), ("molar mass", f"{MOLAR} g/mol"), ("amount of dichromate", f"{SALT:.4f} mmol"), ("two thiosulfates for one iodine", "factor 2"),
         ("amount of thiosulfate", f"{2 * SALT:.3f} mmol"), ("burette", f"{VOLUME} mL"), ("concentration", f"{2 * SALT / VOLUME:.4f} mol/L"))


@figure("a1-08-problem-lie-eight", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A notebook page with seven numbered lines: 0.2451 grams of potassium dichromate, 294.18 grams per mole, 0.8332 millimoles, two thiosulfates for one iodine "
            "with the factor 2, 1.666 millimoles of thiosulfate, 49.87 millilitres, and 0.0334 moles per litre.")
def lie(c):
    page(c, FULL, H)
    sheet(c, 0.7, 0.1, 12.76, 7.4)
    c.segment((1.9, 0.1), (1.9, 7.4), color="#E3A3A3", width=0.8)
    c.text((2.2, 6.85), STRUT + "Thiosulfate against " + ce("K2Cr2O7"), pos="right")
    for k, (what, value) in enumerate(LINES):
        y = 5.95 - 0.85 * k
        c.segment((0.7, y - 0.36), (12.76, y - 0.36), color="#C9D8E8", width=0.6)
        c.text((1.35, y), STRUT + str(k + 1), color="mutedtext")
        c.text((2.2, y), STRUT + what, pos="right")
        c.text((12.3, y), STRUT + value, pos="left")
