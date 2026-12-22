"""P2, Chapter 13, fig:sea-how-far-how-fast. What is left in the air of 100 molecules of extra carbon dioxide (ciais2013, box 6.1)."""

from _p2_13 import BICARB, GAS, SHELL, WATER, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

# after how long, least and most that is still in the air, colour
STEPS = (("at the start", 100, 100, GAS), ("some decades", 50, 67, GAS), ("1,000 years", 15, 40, WATER), ("10,000 years", 10, 25, SHELL),
         ("several 100,000 years", 0, 0, BICARB))
REACTIONS = (("sea, plants", None, None), ("the sea", {"CO2": 1, "CO3^2-": 1, "H2O": 1}, {"HCO3-": 2}),
             ("lime", {"CO2": 1, "CaCO3": 1, "H2O": 1}, {"Ca^2+": 1, "HCO3-": 2}), ("rock", {"CO2": 1, "CaSiO3": 1}, {"CaCO3": 1, "SiO2": 1}))
for _, left, right in REACTIONS:
    if left:
        ch.conserved(left, right)
H = 4.2


@figure("p2-13-how-far-how-fast", size=(FULL, 2.9), kind="graph", aspect="auto",
        alt="Five columns. Of 100 molecules of extra carbon dioxide all are in the air at the start. After some tens of years 50 to 67 are left, after "
            "1000 years 15 to 40, after 10000 years 10 to 25, and after some hundred thousand years none. Between the columns stands what takes them: "
            "sea and plants, the sea, lime and rock.")
def how_far_how_fast(c):
    for k, (when, lo, hi, _) in enumerate(STEPS):
        x = 0.9 + 3.0 * k
        c.path([(x - 0.55, 0), (x + 0.55, 0), (x + 0.55, H), (x - 0.55, H)], closed=True, color="muted", width=0.4)
        if hi:
            c.path([(x - 0.55, 0), (x + 0.55, 0), (x + 0.55, lo / 100 * H), (x - 0.55, lo / 100 * H)], closed=True, width=0.5, fill=tint(GAS, 0.35))
        if hi > lo:
            a, b = lo / 100 * H, hi / 100 * H
            c.path([(x - 0.55, a), (x + 0.55, a), (x + 0.55, b), (x - 0.55, b)], closed=True, width=0.5, dash="dashed", fill=tint(GAS, 0.78))
        c.text((x, H + 0.3), "100" if lo == 100 else "0" if hi == 0 else f"{lo} to {hi}", pos="center")
        c.text((x, 0), when, pos="below", tick=True, gap=5)
    for k, (who, left, right) in enumerate(REACTIONS):
        x = 2.4 + 3.0 * k
        c.arrow((x - 0.7, 1.3), (x + 0.7, 1.3), width=1.2)
        c.text((x, 1.65), who, pos="center")
