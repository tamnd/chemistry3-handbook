"""I2, Chapter 4, fig:cfs-cobalt. The four chlorides of the blue ion from the record 2107224, and six water from the record 2204139."""

import math

from _i2_04 import SIX, digits, model, page
from _i2_numbers import DISTANCES, GAP, TUTTON
from chb.figlib import FULL, figure

COLOURS = "real"
CHLORIDES = ((-1.291, -1.291, -1.345), (-1.291, 1.291, 1.345), (1.291, -1.291, 1.345), (1.291, 1.291, -1.345))         # angstroms


@figure("i2-04-cobalt-chloride-four", size=(FULL, 2.6), aspect="auto", kind="molecule-3d",
        alt="Left a cobalt with four chlorides at the corners of a tetrahedron, all at 227 pm. Right a cobalt with six water at 206 to 210 pm. Under them "
            "the gaps: 3300 and 9300 per centimetre.")
def cobalt_chloride_four(c):
    page(c, FULL, 2.6)
    far = [math.sqrt(sum(u * u for u in p)) for p in CHLORIDES]
    assert all(abs(100 * d - DISTANCES["[CoCl4]2- in Cs3CoCl5"][0][0][1][0]) < 0.1 for d in far)
    model(c, (3.3, 3.75), "Co", [("Cl", tuple(100 * u for u in p)) for p in CHLORIDES], 24, 14, 0.0098, rm=0.42, r=0.42)
    low, high = TUTTON["Co"][0]
    ways = (low, low, (low + high) / 2, (low + high) / 2, high, high)
    model(c, (10.1, 3.75), "Co", [("H2O", tuple(w * u for u in p)) for p, w in zip(SIX, ways, strict=True)], 28, 18, 0.0098, rm=0.42, r=0.42)
    for x, one, key in ((3.3, "four chlorides, 227 pm", "[CoCl4]2-"), (10.1, "six water, 206 to 210 pm", "[Co(H2O)6]2+")):
        c.text((x, 0.75), r"\strut " + one, gap=0)
        c.text((x, 0.3), rf"\strut gap {digits(GAP[key][0])} cm$^{{-1}}$", gap=0, color="muted")
