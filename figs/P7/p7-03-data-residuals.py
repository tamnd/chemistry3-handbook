"""P7, Chapter 3, fig:com-data-residuals. The errors of the law with a size of its own for each salt."""

import math

from _p7 import GREY, STRUT, page, tint
from _p7_03 import gamma, names, salt

from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib import physics as ph

SIZES = (("hcl", "HCl", 0.60), ("nacl", "NaCl", 0.47), ("kno3", "KNO_3", 0.20))


@figure("p7-03-data-residuals", size=(FULL, 2.85), kind="graph",
        alt="Errors in percent against the molality from 0.001 to 1, powers of ten. All three salts lie in the grey band from -1 to 1 up to 0.1. "
            "Then hydrochloric acid leaves it downwards at 0.15, potassium nitrate upwards at 0.22 and sodium chloride downwards at 0.39.")
def residuals(c):
    page(c, FULL, 2.85)
    f = ph.Frame(c, (-3, -0.3), (-8, 5), box=(1.6, 1.35, 10.6, 6.1))
    ticks = (0.001, 0.01, 0.1, 0.5)
    c.path([f(-3, -1), f(-0.3, -1), f(-0.3, 1), f(-3, 1)], closed=True, color=None, fill=tint(GREY, 0.75), layer=BACK)
    f.axes("", "", "", "", xticks=[math.log10(t) for t in ticks], xticklabels=[f"{t:g}" for t in ticks], yticks=(-8, -4, 0, 4), over=0.15)
    names(c, f, "molality, mol/kg", "error, percent", down=0.85, up=0.25)
    for name, words, a in SIZES:
        pts = [f(math.log10(m), 100 * (gamma(m, a) / g - 1)) for m, g in salt(name) if m <= 0.5]
        c.path(pts, width=0.8)
        for x, y in pts:
            if name == "kno3":
                c.path([(x - 0.075, y - 0.075), (x + 0.075, y - 0.075), (x + 0.075, y + 0.075), (x - 0.075, y + 0.075)], closed=True, width=0.9,
                       fill="white", layer=MARK)
            else:
                c.circle((x, y), 0.075, fill="ink" if name == "hcl" else "white", width=0.9, layer=MARK)
        c.text((pts[-1][0] + 0.1, pts[-1][1]), rf"$\mathrm{{{words}}}$, {a:.2f} nm", pos="right", gap=3)
    c.text(f(-2.95, -1.75), STRUT + "1 percent", pos="right", gap=0, color="muted")
