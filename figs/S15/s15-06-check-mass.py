"""S15, Chapter 6, fig:lou-check-mass. A closed box before a reaction, and three boxes to choose from."""

from _s15 import MARK, page
from _s15_06 import crowd

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BEFORE = {"CO": 2, "O2": 1}
AFTER = {"A": {"CO2": 2}, "B": {"CO2": 2, "O2": 1}, "C": {"CO2": 1, "CO": 1}}
ch.conserved(BEFORE, AFTER["A"])
for wrong in "BC":
    try:
        ch.conserved(BEFORE, AFTER[wrong])
    except ValueError:
        continue
    raise AssertionError(wrong)


@figure("s15-06-check-mass", size=(FULL, 1.5), kind="drawing",
        alt="Left a closed box before a reaction, with two molecules of CO and one of O2. An arrow with a question mark. Three boxes: A has two molecules of CO2, B has two molecules of CO2 and one of O2, "
            "C has one molecule of CO2 and one of CO.")
def f(c):
    page(c, FULL, 1.5)
    for k, (x, name, stuff) in enumerate(((0.3, "before", BEFORE), (4.4, "A", AFTER["A"]), (7.5, "B", AFTER["B"]), (10.6, "C", AFTER["C"]))):
        crowd(c, x, 0.3, x + 2.7, 2.95, stuff, r=0.27, seed=3 + k)
        c.text((x + 1.35, 3.3), name, size="" if k == 0 else "large")
    c.arrow((3.2, 1.6), (4.2, 1.6), color=MARK, width=1.4)
    c.text((3.7, 2.0), "?", color=MARK, size="large")
