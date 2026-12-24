"""P7, Chapter 2, fig:sit-any-two-rungs. The 45 cells of ten couples, and where a second table disagrees."""

from _p7 import page, tint
from _p7_02 import POTENTIAL

from chb.figlib import BACK, FULL, figure

SECOND = {"Mg": -2.372, "Zn": -0.7618, "Fe": -0.44, "Pb": -0.126, "AgCl": 0.22233, "Cu": 0.337, "Fe32": 0.771, "Ag": 0.7996,
          "Br2": 1.066, "Cl2": 1.36}
NAMES = {"Mg": "Mg", "Zn": "Zn", "Fe": "Fe", "Pb": "Pb", "AgCl": "AgCl", "Cu": "Cu", "Fe32": "Fe^{3+/2+}", "Ag": "Ag", "Br2": "Br_2",
         "Cl2": "Cl_2"}
ORDER = list(POTENTIAL)
CELLS = {(a, b): POTENTIAL[b] - POTENTIAL[a] for i, a in enumerate(ORDER) for b in ORDER[i + 1:]}
APART = {k: 1000 * (v - SECOND[k[1]] + SECOND[k[0]]) for k, v in CELLS.items()}
FRAMED = {k for k, v in APART.items() if abs(round(v)) > 10}
assert len(CELLS) == 45 and len(FRAMED) == 22 and all({"Mg", "Fe", "Br2"} & set(k) for k in FRAMED)
assert max(CELLS, key=CELLS.get) == ("Mg", "Cl2") and min(CELLS, key=CELLS.get) == ("Fe32", "Ag")


@figure("p7-02-any-two-rungs", size=(FULL, 3.0), kind="graph",
        alt="A triangle of 45 fields with voltages. The rows are magnesium, zinc, iron, lead, silver chloride, copper, two irons, silver "
            "and bromine, the columns the same couples from zinc to chlorine. Twenty-two fields have a thick frame, and all of them "
            "are in the row of magnesium or have iron or bromine in them.")
def rungs(c):
    page(c, FULL, 3.0)
    x0, y1, w, h = 1.6, 6.75, 1.3, 0.72
    for j, b in enumerate(ORDER[1:]):
        c.label((x0 + w * (j + 0.5), y1 + 0.32), r"\mathrm{" + NAMES[b] + "}", pos="center")
    for i, a in enumerate(ORDER[:-1]):
        y = y1 - h * (i + 0.5)
        c.label((x0 + w * i - 0.12, y), r"\mathrm{" + NAMES[a] + "}", pos="left", gap=1)
        for j, b in enumerate(ORDER[1:]):
            if (a, b) not in CELLS:
                continue
            x, thick = x0 + w * j, (a, b) in FRAMED
            c.path([(x + 0.05, y - h / 2 + 0.05), (x + w - 0.05, y - h / 2 + 0.05), (x + w - 0.05, y + h / 2 - 0.05),
                    (x + 0.05, y + h / 2 - 0.05)], closed=True, width=1.6 if thick else 0.4, color="accent" if thick else "muted",
                   fill=tint("accent", 0.88) if thick else "white", layer=BACK)
            c.text((x + w / 2, y), f"{CELLS[a, b]:.3f}")
