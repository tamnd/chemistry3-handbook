"""P7, Chapter 3, fig:com-size-that-moves. The size from each row of three tables."""

import math

from _p7 import STRUT, page
from _p7_03 import REACH, names, salt, thick

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph


def size(m, g):
    return -REACH / (2 * math.log(g)) - thick(m)


ROWS = {s: [(m, size(m, g)) for m, g in salt(s) if 0.01 <= m <= 0.5] for s in ("hcl", "nacl", "kno3")}
assert round(dict(ROWS["nacl"])[0.1], 2) == 0.47


@figure("p7-03-size-that-moves", size=(FULL, 2.75), kind="graph",
        alt="The size in nm against the molality from 0.01 to 0.5 on a scale of powers of ten. Hydrochloric acid rises from "
            f"{ROWS['hcl'][0][1]:.2f} to {ROWS['hcl'][-1][1]:.2f}, sodium chloride stays near 0.47, potassium nitrate lies near 0.2, below the "
            "grey line at 0.27.")
def moves(c):
    page(c, FULL, 2.75)
    f = ph.Frame(c, (-2, -0.3), (0, 0.9), box=(1.5, 1.35, 10.6, 5.9))
    ticks = (0.01, 0.02, 0.05, 0.1, 0.2, 0.5)
    f.axes("", "", "", "", xticks=[math.log10(t) for t in ticks], xticklabels=[f"{t:g}" for t in ticks], yticks=(0, 0.2, 0.4, 0.6, 0.8), over=0.15)
    names(c, f, "molality, mol/kg", "size from this row, nm", down=0.85, up=0.25)
    c.segment(f(-2, 0.27), f(-0.3, 0.27), color="muted", width=2.2)
    c.text(f(-1.98, 0.32), STRUT + "potassium and fluoride touch", pos="right", gap=0, color="muted")
    for s, words in (("hcl", "HCl"), ("nacl", "NaCl"), ("kno3", "KNO_3")):
        pts = [f(math.log10(m), a) for m, a in ROWS[s]]
        c.path(pts, width=0.8)
        for x, y in pts:
            if s == "kno3":
                c.path([(x - 0.08, y - 0.08), (x + 0.08, y - 0.08), (x + 0.08, y + 0.08), (x - 0.08, y + 0.08)], closed=True, width=0.9,
                       fill="white", layer=MARK)
            else:
                c.circle((x, y), 0.08, fill="ink" if s == "hcl" else "white", width=0.9, layer=MARK)
        c.label((pts[-1][0] + 0.2, pts[-1][1]), rf"\mathrm{{{words}}}", pos="right", gap=2)
