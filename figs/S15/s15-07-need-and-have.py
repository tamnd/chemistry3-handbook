"""S15, Chapter 7, fig:run-need-bars. The hydrogen that 0.500 mol of O2 need, and the hydrogen that is there."""

from _s15 import BUILDS, MARK, STRUT, page
from _s15_07 import MASS, bar, run

from chb.figlib import FULL, figure

HAVE, NEED = 4.00 / MASS["H2"], 2 * 16.0 / MASS["O2"]
LEFT = run({"H2": 2, "O2": 1}, {"H2O": 2}, {"H2": HAVE, "O2": 16.0 / MASS["O2"]})[2]["H2"]
assert f"{HAVE:.2f} {NEED:.2f} {LEFT:.2f}" == "1.98 1.00 0.98"
X = lambda n: 3.0 + 4.6 * n      # cm on the page for moles of H2


@figure("s15-07-need-and-have", size=(FULL, 1.75), kind="drawing",
        alt="Two bars above a line from 0 to 2 mol of H2. The need: 1.00 mol. The have: 1.98 mol, and the part after 1.00 mol is hatched with a dashed edge. It is the 0.98 mol that are left over.")
def f(c):
    page(c, FULL, 1.75)
    bar(c, X(0), 2.85, X(NEED), 3.65, MARK, sign=r"1.00 mol")
    bar(c, X(0), 1.55, X(NEED), 2.35, BUILDS, k=0.7, sign=r"used")
    bar(c, X(NEED), 1.55, X(HAVE), 2.35, BUILDS, dash=True)
    c.text((X(NEED + LEFT / 2), 2.68), STRUT + "0.98 mol left over")
    c.text((2.8, 3.25), STRUT + "the need", pos="left")
    c.text((2.8, 1.95), STRUT + "is there", pos="left")
    c.arrow((X(0), 1.2), (X(2.18), 1.2), width=1.0)
    for k in range(5):
        c.segment((X(k / 2), 1.12), (X(k / 2), 1.28), width=0.8)
        c.text((X(k / 2), 1.1), f"{k / 2:g}", pos="below", gap=1)
    c.text((X(1), 0.3), r"moles of H$_2$")
