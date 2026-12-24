"""T1, Chapter 2, Section 4. Sixty-two molecules of a chimney gas, and the same without its water."""

from _t1 import page, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.75
WET = {"O2": 2, "CO2": 5, "H2O": 10, "N2": 45}
DRY = {k: v for k, v in WET.items() if k != "H2O"}
assert (sum(WET.values()), sum(DRY.values())) == (62, 52)
assert (f"{200 / 62:.1f}", f"{200 / 52:.1f}") == ("3.2", "3.8")


@figure("t1-02-wet-and-dry-gas", size=(FULL, H), kind="particles",
        alt="Two boxes of molecules. The left one, the wet gas, has 45 molecules of nitrogen, 10 of water, 5 of carbon dioxide and 2 of oxygen: 2 of 62 are oxygen, 3.2 percent. The right one, the dry gas, has the same without the water: 2 of 52 are oxygen, 3.8 percent.")
def way(c):
    page(c, FULL, H)
    for x, mix, name, line in ((0.3, WET, "wet gas", "oxygen: 2 of 62, or 3.2 percent"), (7.2, DRY, "dry gas", "oxygen: 2 of 52, or 3.8 percent")):
        b = pt.box(c, x, 1.95, x + 5.95, 6.0)
        pt.fill(c, b, mix, r=0.135, seed=5, gap=0.05)
        words(c, x + 2.97, 6.4, name)
        words(c, x + 2.97, 1.5, line)
    c.arrow((6.35, 4.0), (7.1, 4.0), width=1.4)
    pt.key(c, (1.2, 0.75), {"N2": 1, "H2O": 1, "CO2": 1, "O2": 1}, r=0.2, step=2.5)
    pt.not_to_scale(c, (11.9, 0.75))
