"""T4, Chapter 12, Section 3. Where the methanol of 2024 went. Shares in round numbers from methanex2024, 97 million tonnes in all."""

import os
import sys

from _t4_12 import FULL, GONE, GREY, MASS, figure, page, says, words

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "T1"))
from _t1_sankey import Bands  # noqa: E402

H = 3.1
ALL = 97
BRANCH = (("formaldehyde, for glue and resins", 25, "#B45309"), ("acetic acid", 10, "#0F6868"), ("other substances", 15, GREY), ("fuel, heat and ships", 30, "#B91C1C"), ("alkenes, for plastics", 20, "#1D4ED8"))
assert sum(b[1] for b in BRANCH) == 100


@figure("t4-12-tree-of-methanol", size=(FULL, H), kind="graph",
        alt="A picture of bands whose width is the mass. From the left come 97 million tonnes of methanol. They split into formaldehyde for glue and resins 24, acetic acid 10, other substances 15, fuel, heat and ships 29, and alkenes for plastics 19 million tonnes.")
def way(c):
    page(c, FULL, H)
    s = Bands(c, per_cm=20)
    flows = [ALL * b[1] / 100 for b in BRANCH]
    s.band((0.3, 4.1), (2.6, 4.1), ALL, MASS)
    words(c, 1.45, 4.1, ["methanol", f"{ALL}"])
    starts, y = s.split(4.1, flows), 6.75
    for (name, _, ink), f, a in zip(BRANCH, flows, starts):
        half = s.wide(f) / 2
        s.band((2.6, a), (7.2, y - half), f, ink, k=0.5)
        words(c, 7.35, y - half, f"{f:.0f}", pos="right", colour=ink)
        words(c, 8.15, y - half, name, pos="right")
        y -= 2 * half + 0.38
    s.ruler(0.45, 0.3, 20, "20 million tonnes")
    says(c, 13.3, 7.45, "computed from round shares, million tonnes")
