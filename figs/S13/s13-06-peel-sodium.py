"""S13, Chapter 6, fig:tea-peel-sodium. Three electrons of sodium are taken, and each has its price."""

from _s13 import page, electron
from _s13_06 import PRICES, bars, core, crowd, eV

from chb.figlib import FULL, figure

NA = PRICES["Na"]
assert [eV(v) for v in NA[:3]] == ["5.14", "47.3", "71.6"] and round(sum(NA[:3])) == 124


@figure("s13-06-peel-sodium", size=(FULL, 2.7), kind="drawing",
        alt="On the left a nucleus with 11 plus and eight electrons around it. The ion has the charge 3 plus. In the middle lie "
            "the three electrons that were taken. On the right stand three bars for their prices: 5.14, 47.3 and 71.6 "
            "electronvolts. A dashed place waits for the fourth price.")
def peel(c):
    page(c, FULL, 2.7)
    crowd(c, 1.9, 3.8, 8, 1.5, hole=0.6, r=0.15)
    core(c, 1.9, 3.8, 11, r=0.42)
    c.label((1.9, 1.6), r"\mathrm{Na^{3+}}", pos="center")
    c.text((1.9, 1.0), "8 electrons are left")
    for k in range(3):
        electron(c, 4.6 + 0.45 * k, 3.8, 0.15)
    c.text((5.05, 3.2), "3 are taken")
    top = bars(c, (6.9, 1.6, 12.9, 6.2), NA[:3] + (0,), 100, numbers=[eV(v) for v in NA[:3]] + [""])
    x = top[3][0]
    c.path([(x - 0.54, 1.6), (x - 0.54, 6.1), (x + 0.54, 6.1), (x + 0.54, 1.6)], color="muted", width=0.8, dash="dashed")
    c.label((x, 3.6), "?", pos="center", size="large")
    for k, (u, _) in enumerate(top):
        c.label((u, 1.6), str(k + 1), pos="below", size="footnotesize", gap=3, tick=True)
    c.text((9.9, 0.55), "electron taken, price in eV")
