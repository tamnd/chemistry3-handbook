"""P7, Chapter 8, fig:wal-squid-numbers. The ions of the fibre and of sea water, as Hodgkin and Katz used them, and their balances."""

from _p7 import ANION, CATION, STRUT, page
from _p7_08 import FIBRE, SEA, WARM, balance

from chb.figlib import FULL, figure

ROWS = [(n, s, SEA[s], FIBRE[s], balance(SEA[s], FIBRE[s], WARM, -1 if s == "Cl" else 1)) for n, s in (("potassium", "K"), ("sodium", "Na"), ("chloride", "Cl"))]
assert [round(r[4]) for r in ROWS] == [-90, 47, -55]


@figure("p7-08-squid-numbers", size=(FULL, 2.6), kind="graph",
        alt="Bars for three ions, inside and outside the fibre, in millimoles per litre. Potassium: 345 inside, 10 outside, balance at minus 90 millivolts. "
            "Sodium: 72 inside, 455 outside, balance at plus 47. Chloride: 61 inside, 540 outside, balance at minus 55.")
def numbers(c):
    page(c, FULL, 2.6)
    x0, k = 3.75, 6.2 / 540
    for m, (name, _, out, inside, e) in enumerate(ROWS):
        y = 4.75 - 1.55 * m
        colour = ANION if name == "chloride" else CATION
        c.text((0.3, y), STRUT + name, pos="right", gap=0)
        for dy, value, words, full in ((0.27, inside, "inside", True), (-0.27, out, "outside", False)):
            c.text((x0 - 0.1, y + dy), STRUT + words, pos="left", gap=1, color="mutedtext")
            c.path([(x0, y + dy - 0.2), (x0 + k * value, y + dy - 0.2), (x0 + k * value, y + dy + 0.2), (x0, y + dy + 0.2)], closed=True,
                   color=colour, width=1.0, fill=colour if full else "white")
            c.text((x0 + k * value, y + dy), f"${value:g}$", pos="right", gap=3)
        c.text((12.0, y), f"${e:+.0f}$ mV")
        if m:
            c.segment((0.3, y + 0.78), (13.1, y + 0.78), color="light", width=0.5)
    c.segment((x0, 0.95), (x0, 5.4), width=0.8)
    c.text((x0, 5.95), STRUT + "ions, mmol/L", pos="right", gap=0)
    c.text((12.0, 5.95), STRUT + "stops at")
    c.text((x0, 0.5), STRUT + "voltages: inside minus outside, 21 °C", pos="right", gap=0, color="mutedtext")
