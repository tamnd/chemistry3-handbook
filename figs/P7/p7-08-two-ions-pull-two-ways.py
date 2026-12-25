"""P7, Chapter 8, fig:wal-two-ions-pull-two-ways. A scale of voltages with the balances of potassium and sodium, and the net flows between them."""

from _p7 import CATION, STRUT, page
from _p7_08 import CELL_IN, CELL_OUT, K, MARK, NA, balance, flux, potassium, sodium, tint, wall, water

from chb.figlib import FULL, figure

E_K, E_NA = balance(4, 100), balance(145, 12)
assert (round(E_K, 1), round(E_NA, 1)) == (-86.0, 66.6)
SEEN = (-70, 0, 50)
FLOWS = [(flux(1, CELL_IN["K"], CELL_OUT["K"], v), flux(1, CELL_IN["Na"], CELL_OUT["Na"], v)) for v in SEEN]
assert all(k > 0 > na for k, na in FLOWS)


@figure("p7-08-two-ions-pull-two-ways", size=(FULL, 2.9), kind="drawing",
        alt="A scale of voltages from minus 100 to plus 80 millivolts. The balance of potassium is marked at minus 86, that of sodium at plus 66.6. Above the "
            "scale stand three pieces of wall, at minus 70, 0 and plus 50. In each an arrow of potassium goes out and an arrow of sodium comes in. At "
            "minus 70 the potassium arrow is short and the sodium arrow long, at plus 50 it is the other way round.")
def two(c):
    page(c, FULL, 2.9)

    def at(mv):
        return 0.9 + (mv + 100) * 11.8 / 180

    y0, longest = 1.55, max(max(k, -na) for k, na in FLOWS)
    c.path([(at(E_K), y0), (at(E_NA), y0), (at(E_NA), y0 + 0.28), (at(E_K), y0 + 0.28)], closed=True, color=None, fill=tint(CATION, 0.88))
    c.arrow((at(-100), y0), (at(82), y0), width=0.9)
    for v in (-50, 0, 50):
        c.segment((at(v), y0), (at(v), y0 - 0.12), width=0.8)
        c.text((at(v), y0 - 0.12), f"${v}$", pos="below", gap=2)
    for v, name in ((E_K, K), (E_NA, NA)):
        c.segment((at(v), y0 - 0.12), (at(v), y0 + 0.75), color=CATION, width=1.8)
        c.text((at(v), y0 - 0.12), f"${v:.1f}$", pos="below", gap=2, color=CATION)
        c.text((at(v), y0 + 0.75), STRUT + name + " at rest", pos="above", gap=1, color=CATION)
    c.text((at(-18), 0.45), STRUT + "voltage of the inside against the outside, mV")
    for v, (k, na) in zip(SEEN, FLOWS, strict=True):
        x = {-70: 3.3, 0: 7.0, 50: 10.6}[v]
        water(c, x - 1.6, 3.35, x + 1.6, 5.75)
        wall(c, x - 0.15, 3.35, x + 0.15, 5.75, doors=(4.0, 5.05), gap=0.36, block=0.22)
        for flow, y, draw in ((k, 5.05, potassium), (na, 4.0, sodium)):
            half = 0.32 + 1.0 * abs(flow) / longest
            s = 1 if flow > 0 else -1
            c.arrow((x - s * half, y), (x + s * half, y), color=CATION, width=1.6, layer=MARK)
            draw(c, x - s * (half + 0.16), y, 0.14)
        c.segment((at(v), y0 + 0.3), (x, 3.3), color="muted", width=0.7, dash="dotted")
        c.text((x, 5.8), STRUT + f"at ${v}$ mV", pos="above", gap=0)
        c.text((x - 1.58, 3.5), STRUT + "in", pos="right", gap=0, color="mutedtext")
        c.text((x + 1.58, 3.5), STRUT + "out", pos="left", gap=0, color="mutedtext")
    c.text((12.35, 5.05), STRUT + K, pos="right", gap=0)
    c.text((12.35, 4.0), STRUT + NA, pos="right", gap=0)
