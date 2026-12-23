"""S15, Chapter 4, fig:kar-against-hydrogen. Eight gases against hydrogen, as bars."""

from _s15 import MARK, STRUT, page
from _s15_04 import D, RHO

from chb.figlib import FULL, figure, tint

ROWS = (("hydrogen", "H2"), ("helium", "He"), ("methane", "CH4"), ("ammonia", "NH3"), ("nitrogen", "N2"), ("air", "air"), ("oxygen", "O2"), ("carbon dioxide", "CO2"))
READ = {"H2": 0.0813, "He": 0.161, "CH4": 0.648, "NH3": 0.694, "N2": 1.131, "air": 1.169, "O2": 1.292, "CO2": 1.784}  # g in one litre
SAID = {"H2": "1", "He": "1.98", "CH4": "7.97", "NH3": "8.54", "N2": "13.9", "air": "14.4", "O2": "15.9", "CO2": "21.9"}
for _g, _t in SAID.items():
    assert abs(RHO[_g] - READ[_g]) < 0.0006 and f"{READ[_g] / READ['H2']:.3g}" == _t and abs(D[_g] - float(_t)) < 0.06


@figure("s15-04-against-hydrogen", size=(FULL, 2.55), kind="graph",
        alt="Eight bars that start at 0. The density against hydrogen is 1 for hydrogen, 1.98 for helium, 7.97 for methane, 8.54 for ammonia, 13.9 for nitrogen, 14.4 for air, 15.9 for oxygen and 21.9 for carbon dioxide.")
def bars(c):
    page(c, FULL, 2.55)
    x0, k, high = 2.9, 0.4, 0.62
    for t in (0, 5, 10, 15, 20):
        c.segment((x0 + k * t, 0.95), (x0 + k * t, 1.07), color="muted", width=0.6)
        c.text((x0 + k * t, 0.68), str(t))
    c.segment((x0, 1.07), (x0 + k * 23, 1.07), color="muted", width=0.6)
    c.text((x0 + k * 10, 0.2), "how many times as heavy as hydrogen")
    for i, (name, g) in enumerate(ROWS):
        y = 5.9 - high * i
        colour = "#64748B" if g == "H2" else MARK
        c.rounded_rect(x0, y - 0.2, x0 + k * D[g], y + 0.2, 0.02, width=0.7, color=colour, fill=tint(colour, 0.55))
        c.text((x0 - 0.12, y), STRUT + name, pos="left")
        c.text((x0 + k * D[g] + 0.08, y), STRUT + SAID[g], pos="right")
