"""A1, Chapter 9, fig:grv-one-gram. How much of one gram of a solid is the thing that was asked for, for six solids."""

from _a1_09 import ANALYTE, RIM, STRUT, page, tint

from chb.figlib import FULL, figure

H = 2.75
M = {"H": 1.008, "B": 10.81, "C": 12.011, "N": 14.007, "O": 15.999, "S": 32.06, "Cl": 35.45, "K": 39.098, "Ca": 40.078, "Fe": 55.845, "Ni": 58.693, "Ag": 107.8682, "Ba": 137.327}


def mass(**n):
    return sum(M[k] * v for k, v in n.items())


ROWS = (("calcium", r"\mathrm{CaO}", M["Ca"] / mass(Ca=1, O=1)), ("iron", r"\mathrm{Fe_2O_3}", 2 * M["Fe"] / mass(Fe=2, O=3)),
        ("sulfate", r"\mathrm{BaSO_4}", mass(S=1, O=4) / mass(Ba=1, S=1, O=4)), ("chloride", r"\mathrm{AgCl}", M["Cl"] / mass(Ag=1, Cl=1)),
        ("nickel", r"\mathrm{Ni(C_4H_7N_2O_2)_2}", M["Ni"] / mass(Ni=1, C=8, H=14, N=4, O=4)), ("potassium", r"\mathrm{KB(C_6H_5)_4}", M["K"] / mass(K=1, B=1, C=24, H=20)))
assert [round(r[2], 3) for r in ROWS] == [0.715, 0.699, 0.412, 0.247, 0.203, 0.109]


@figure("a1-09-one-gram-of-solid", size=(FULL, H), aspect="auto", kind="graph",
        alt="Six bars of the same length, one gram each. The coloured part is " + ", ".join(f"{f:.3f} gram of {n}" for n, _, f in ROWS) + ".")
def grams(c):
    page(c, FULL, H)
    x0, x1 = 5.1, 11.6
    c.text((0.15, 6.5), STRUT + "\\textbf{the solid}", pos="right")
    c.text((x0, 6.5), STRUT + "\\textbf{one gram of it}", pos="right")
    c.text((13.3, 6.5), STRUT + "\\textbf{factor}", pos="left")
    for i, (name, formula, f) in enumerate(ROWS):
        y = 5.6 - 0.98 * i
        m = x0 + f * (x1 - x0)
        c.text((0.15, y), f"${formula}$", pos="right")
        c.polygon([(m, y - 0.29), (x1, y - 0.29), (x1, y + 0.29), (m, y + 0.29)], fill="#F8FAFC", color=RIM, width=0.9)
        c.polygon([(x0, y - 0.29), (m, y - 0.29), (m, y + 0.29), (x0, y + 0.29)], fill=tint(ANALYTE, 0.6), color=ANALYTE, width=1.1)
        if f > 0.35:
            c.text(((x0 + m) / 2, y), STRUT + name)
        else:
            c.text((m + 0.1, y), STRUT + name, pos="right", color=ANALYTE)
        c.text((13.3, y), f"{f:.3f}", pos="left")
