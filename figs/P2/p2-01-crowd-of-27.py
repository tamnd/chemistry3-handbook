"""P2, Chapter 1, fig:eqp-crowd-of-27. The line of the petrol read as one meeting: 2 octane and 25 oxygen."""

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

ch.conserved({"C8H18": 2, "O2": 25}, {"CO2": 16, "H2O": 18})
ALT = ("A box full of molecules: two long chains of octane, with 8 carbon and 18 hydrogen atoms each, and "
       "25 molecules of oxygen.")
S = 0.62                                               # the step of the chain
CHAIN = [("C", S * (i - 3.5), 0.16 * (-1) ** i) for i in range(8)]
OCTANE = list(CHAIN)
for _i, (_, _x, _y) in enumerate(CHAIN):
    _s = 1 if _y > 0 else -1
    OCTANE += [("H", _x - 0.15, _y + _s * 0.55), ("H", _x + 0.15, _y + _s * 0.6)]
OCTANE += [("H", CHAIN[0][1] - 0.58, 0.02), ("H", CHAIN[7][1] + 0.58, -0.02)]
assert len(OCTANE) == 26


@figure("p2-01-crowd-of-27", size=(WIDE, 2.7), alt=ALT, kind="particles")
def crowd(c):
    v = ch.box(c, 0, 0, 10.6, 6.2)
    ch.fill(c, v, {"C8H18": 2, "O2": 25}, r=0.3, seed=4, shapes={"C8H18": OCTANE}, gap=0.12)
    assert len(v.places) == 27 and v.atoms == {"C": 16, "H": 36, "O": 50}
