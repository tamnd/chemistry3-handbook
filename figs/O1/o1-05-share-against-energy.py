"""O1, Chapter 5, fig:trn-share-energy. The share of the outward chair against the cost of the upright place, with ten groups."""

import numpy as np
from _o1_05r import COLD, COST, DEAR, formula, outward_share, page, ph

from chb.figlib import FULL, figure

H = 2.7
SHOWN = {"F": (-0.25, 0.22), "Br": (-0.32, 0.22), "Cl": (0.3, -0.22), "OCH3": (0.6, -0.12), "OH": (0.4, -0.18), "COOH": (0.0, -0.34),
         "NH2": (-0.05, 0.32), "CH3": (0.18, -0.34), "CH(CH3)2": (0.0, -0.34), "CN": (0.38, -0.2)}
assert round(100 * outward_share(COST["F"])) == 56 and round(100 * outward_share(COST["CH(CH3)2"])) == 98


@figure("o1-05-share-against-energy", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve that starts at 50 percent for no cost, rises fast to 81 percent at 3.6 kilojoules per mole, and then slowly to 95 percent at "
            "7.1 and 98 percent at 9.2. Ten groups are marked on it: F, CN, Br, Cl, OCH3, OH, COOH, NH2, CH3 and CH(CH3)2.")
def share_energy(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 10), (50, 100), box=(1.6, 1.3, 12.6, 6.1))
    f.axes("", "", xticks=range(0, 11, 2), yticks=(50, 60, 70, 80, 90, 100), over=0.0)
    c.text((3.4, 6.5), "percent of the rings with the group outward")
    c.text((7.1, 0.45), "cost of the upright place in kJ/mol")
    e = np.linspace(0, 10, 81)
    f.curve((e, [100 * outward_share(x) for x in e]), color=COLD)
    for name, d in SHOWN.items():
        p = f(COST[name], 100 * outward_share(COST[name]))
        c.point(p, color=DEAR, r=2.6)
        c.text(p + d, formula(name))
