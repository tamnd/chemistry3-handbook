"""P7, Chapter 4, fig:lay-dip-fills-with-salt. Six curves of the capacitance, from data/P7/platinum-dip."""

from _p7 import STRUT, page
from _p7_04 import SALT, capacitance, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DASH = {"0": "solid", "0.1": "dashed", "0.3": "dash dot", "0.5": "dotted", "1": "dashed", "5": "solid"}


@figure("p7-04-dip-fills-with-salt", size=(FULL, 3.2), kind="graph",
        alt="The capacitance from 0.45 to 0.62 volts, for six amounts of added salt. At 0.53 volts the six curves stand at 54, 61, 79, 97, 112 and 139 microfarads for "
            "each square centimetre. The lowest has a deep dip there, and the highest has a hump. At the right end all of them rise.")
def fills(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (0.45, 0.62), (0, 160), box=(1.5, 1.2, 10.6, 6.8))
    f.axes("", "", "", "", xticks=(0.45, 0.5, 0.55, 0.6), yticks=(0, 40, 80, 120, 160), over=0.15)
    names(c, f, "volts against hydrogen in the same acid", "measured, µF/cm²")
    for k in SALT:
        pts = [(e, v) for e, v in capacitance("sodium", k) if 0.4499 < e < 0.6201 and v <= 160]
        f.curve(([e for e, _ in pts], [v for _, v in pts]), dash=DASH[k], width=1.8 if k in ("0", "5") else 1.2, color="accent" if k in ("0", "5") else "ink")
    c.text((10.9, 6.1), STRUT + "salt added,", pos="right", gap=0)
    c.text((10.9, 5.68), STRUT + "mmol/L", pos="right", gap=0)
    for k in SALT:
        v = dict(capacitance("sodium", k))[0.53]
        c.text(f(0.53, v), STRUT + k, pos="below" if k == "0" else "above", gap=2, color="accent" if k in ("0", "5") else "ink")
