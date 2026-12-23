"""S15, Chapter 3, fig:tbl-cross-the-map. The still of the moving figure cross-the-map: from 4.0 g of sugar to its molecules."""

from _s15 import MARK, page
from _s15_03 import N_A, mole_map, molar, sci

from chb.figlib import FULL, figure

SUGAR = molar({"C": 12, "H": 22, "O": 11})
assert f"{SUGAR:.1f}" == "342.3"
N = 4.0 / SUGAR * N_A
assert f"{4.0 / SUGAR:.4f}" == "0.0117"
assert f"{N:.1e}" == "7.0e+21"


@figure("s15-03-cross-the-map", size=(FULL, 1.95), kind="map",
        alt="The map with numbers for sugar. Mass 4.0 g, then divided by 342.3 g/mol gives 0.0117 mol in the middle, then times 6.02 times ten to the 23 gives 7.0 times ten to the 21 molecules.")
def f(c):
    page(c, FULL, 1.95)
    mole_map(c, 0.25, 2.2, values={"m": r"4.0\ \mathrm{g}", "n": r"0.0117\ \mathrm{mol}", "N": sci(N, 2)}, back=("", ""),
             there=(r"{\div}\,342.3", r"{\times}\," + sci(N_A)))
    for x, t in ((4.2, "first road"), (9.35, "second road")):
        c.text((x, 1.55), t, pos="center", color=MARK)
    c.label((1.6, 1.0), r"\mathrm{C_{12}H_{22}O_{11}}", pos="center")
    c.text((6.75, 1.0), "stop and say: mol of what?", pos="center", color="mutedtext")
    c.text((11.9, 1.0), "molecules", pos="center")
    c.text((6.75, 4.35), "4.0 g of sugar", pos="center", size="large")
