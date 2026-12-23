"""A1, Chapter 4, fig:spc-thinner. Hydrochloric and ethanoic acid at four concentrations on a scale of the pH.
The still twin of interactive/thinner-and-thinner."""

import math

from _a1_04 import ANALYTE, GREY, PKA, STRUT, TITRANT, page, solve

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ACID = PKA["ethanoic acid"]
ROWS = []
for k in (2, 4, 6, 8):
    ct = 10.0 ** -k
    strong = -math.log10((ct + math.sqrt(ct * ct + 4e-14)) / 2)
    assert abs(strong - solve([], minus=ct)) < 1e-9
    ROWS.append((k, strong, solve([(ACID, ct, 0)])))
assert [round(s, 2) for _, s, _ in ROWS] == [2.00, 4.00, 6.00, 6.98] and [round(w, 2) for *_, w in ROWS] == [3.39, 4.47, 6.02, 6.98]


@figure("a1-04-thinner-and-thinner", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Four rows on a pH scale from 1 to 8, with a line at 7. At 10^-2 mol/L the strong acid stands at 2.00 and the weak one at 3.39. At 10^-4: 4.00 and 4.47. At "
            "10^-6: 6.00 and 6.02. At 10^-8 both stand at 6.98.")
def thin(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (1, 8), (0, 4), box=(1.9, 1.0, 13.1, 5.1))
    f.axes("", "", "", "", xticks=range(1, 9), yticks=(), grid=True)
    c.segment(f(7, 0), f(7, 4), color=GREY, width=1.8)
    c.text((f(7, 0)[0], 5.75), STRUT + "pure water", color=GREY)
    c.text((0.05, 5.75), STRUT + "acid, mol/L", pos="right", color="mutedtext")
    for i, (k, strong, weak) in enumerate(ROWS):
        y = f(0, 3.5 - i)[1]
        c.text((1.0, y), f"$10^{{-{k}}}$")
        a, b = f(strong, 0)[0], f(weak, 0)[0]
        c.segment((a, y), (b, y), color="light", width=2.0)
        c.polygon([(a - 0.17, y), (a, y - 0.17), (a + 0.17, y), (a, y + 0.17)], fill="white", color=TITRANT, width=1.8)
        c.circle((b, y), 0.1, n=24, fill=ANALYTE, color="white", width=0.6)
        c.text((a - 0.3, y), f"{strong:.2f}", pos="left", color=TITRANT)
        c.text((b + 0.3, y), f"{weak:.2f}", pos="right", color=ANALYTE)
    a, b = f(3.9, 0)[0], f(6.2, 0)[0]
    y = 5.75
    c.polygon([(3.4 - 0.17, y), (3.4, y - 0.17), (3.57, y), (3.4, y + 0.17)], fill="white", color=TITRANT, width=1.8)
    c.text((3.7, y), STRUT + "hydrochloric acid", pos="right", color=TITRANT)
    c.circle((7.4, y), 0.12, n=24, fill=ANALYTE, color="white", width=0.6)
    c.text((7.65, y), STRUT + "ethanoic acid", pos="right", color=ANALYTE)
    c.text(((f(1, 0)[0] + f(8, 0)[0]) / 2, 0.22), "pH", color="mutedtext")
