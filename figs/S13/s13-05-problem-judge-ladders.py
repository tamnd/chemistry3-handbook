"""S13, Chapter 5, fig:fla-problem-judge-ladders. Three lines with packets of 1.0, 1.5 and 2.5 eV, and three ladders. A makes a
step of each line and is wrong; B and C both give the three lines."""

from _s13 import page
from _s13_05 import step

from chb.figlib import FULL, figure

LADDERS = (("A", (0.0, 1.0, 1.5, 2.5)), ("B", (0.0, 1.0, 2.5)), ("C", (0.0, 1.5, 2.5)))
for _name, _steps in LADDERS[1:]:
    assert sorted(a - b for a in _steps for b in _steps if a > b) == [1.0, 1.5, 2.5]


@figure("s13-05-problem-judge-ladders", size=(FULL, 2.3), kind="energy-profile",
        alt="Left, three packets of light with 1.0, 1.5 and 2.5 electronvolts. Then three ladders. A has steps at 0, 1.0, 1.5 and 2.5. B has steps at 0, 1.0 and 2.5. C has steps at 0, 1.5 and 2.5 electronvolts.")
def ladders(c):
    page(c, FULL, 2.3)
    base, k = 0.95, 1.55
    c.text((1.35, 5.4), r"\strut the packets", gap=0)
    for j, e in enumerate((1.0, 1.5, 2.5)):
        c.arrow((0.6 + 0.75 * j, base + k * e), (0.6 + 0.75 * j, base), color="#0F6868", width=2.2)
        c.text((0.6 + 0.75 * j, 0.6), f"{e:.1f}", gap=0, size="small")
    c.text((1.35, 0.2), "eV", gap=0, size="small")
    c.segment((2.95, 0.4), (2.95, 5.5), color="muted", width=0.6)
    for j, (name, steps) in enumerate(LADDERS):
        x0 = 3.5 + 3.3 * j
        c.text((x0 + 0.95, 5.4), rf"\strut \textbf{{{name}}}", gap=0)
        for e in steps:
            step(c, x0, x0 + 1.9, base + k * e, f"{e:.1f} eV" if e else "0")
