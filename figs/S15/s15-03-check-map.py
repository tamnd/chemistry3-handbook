"""S15, Chapter 3, fig:tbl-check-map. A walk for water with an empty place and a road without its sign."""

from _s15 import page
from _s15_03 import N_A, mole_map, sci

from chb.figlib import FULL, figure

assert f"{9.0 / 18.0 * N_A:.1e}" == "3.0e+23"


@figure("s15-03-check-map", size=(FULL, 1.8), kind="map",
        alt="The map for water. Mass 9.0 g, then a road with the sign: divide by 18.0 g/mol. The place in the middle has an empty field for the moles. The second road has an empty sign. On the right stands 3.0 times ten to the 23 molecules.")
def f(c):
    page(c, FULL, 1.8)
    at = mole_map(c, 0.25, 2.1, values={"m": r"9.0\ \mathrm{g}", "n": "?", "N": sci(3.0e23, 2)}, signs=("M", None),
                  there=(r"{\div}\,18.0", "?"), back=("", ""))
    c.text((at["m"][0], 0.9), "of water", pos="center")
    c.text((at["n"][0], 0.9), "of water molecules", pos="center")
    c.text((at["N"][0], 0.9), "molecules", pos="center")
