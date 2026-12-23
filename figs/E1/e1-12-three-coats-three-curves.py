"""E1, Chapter 12, fig:pil-three-coats. The same amount in a plain tablet, in one that waits two hours and in one that lets go slowly."""

import numpy as np
from _e1 import page
from _e1_12 import ACTIVE, COAT, one_tablet

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

XS = np.linspace(0, 24, 400)
CURVES = {"plain": [one_tablet(x) for x in XS], "waits": [one_tablet(x - 2.5) for x in XS], "slow": [one_tablet(x, enter=0.12) for x in XS]}
TOP = {k: max(v) for k, v in CURVES.items()}
AT16 = {k: float(np.interp(16, XS, v)) for k, v in CURVES.items()}
assert TOP["slow"] < 0.6 * TOP["plain"] and abs(TOP["waits"] - TOP["plain"]) < 0.01
assert AT16["slow"] > AT16["waits"] > AT16["plain"]


@figure("e1-12-three-coats-three-curves", size=(FULL, 2.4), kind="graph",
        alt="Three curves of the amount in the blood against the time from 0 to 24 hours. The plain tablet has a high top after two hours. The tablet that waits has the same curve, two and a half "
            "hours later. The slow tablet has a low, wide top after about seven hours and has the most of the three after 16 hours.")
def three(c):
    page(c, FULL, 2.4)
    f = ph.Frame(c, (0, 24), (0, 0.8), box=(0.6, 1.0, 12.9, 5.2))
    f.axes("", "", "", "", xticks=range(0, 25, 4), yticks=(), over=(0.2, 0.15))
    for k, col, dash in (("plain", ACTIVE, "solid"), ("waits", COAT, "dashed"), ("slow", "#0F6868", "solid")):
        c.path(f.pts(XS, CURVES[k]), color=col, width=1.8, dash=dash)
    c.text(f(1.89, 0.77), "plain", pos="center", gap=0, color=ACTIVE, halo=True)
    c.text(f(5.4, 0.7), "waits for the gut", pos="right", gap=0, color=COAT, halo=True)
    c.text(f(12.3, 0.4), "lets go slowly", pos="right", gap=0, color="#0F6868", halo=True)
    c.text((13.1, 0.3), "hours after the tablet", pos="left", gap=0)
    c.text((0.8, 5.7), "amount in the blood", pos="right", gap=0)
