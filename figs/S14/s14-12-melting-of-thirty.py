"""S14, Chapter 12, fig:des-melting-of-thirty. Where the solid ends, for thirty substances, in four rows and one for the unsure."""

from _s14_12 import COLOUR, badge, page, tex, thirty, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib.physics import Frame

ROWS = ("molecular", "ionic", "metallic", "giant", "between")
NAMED = {"SiO2": 1, "C": 1, "W": 1, "Fe": 1, "Cu": -1, "Al": 1, "MgO": 1, "CaF2": 1, "NaF": -1, "NaCl": 1, "Si": 1, "SiC": 1, "AgCl": -1, "NH4Cl": 1,
         "Na": 1}
LOW = {"N2": 1, "CH4": -1, "CH3OH": (1, -0.45), "NH3": -1, "SnCl4": (1, 0.12), "H2O": -1, "I2": 1, "C12H22O11": 1, "Hg": 1, "Ga": -1, "Na": -1, "AlCl3": 1, "CO2": (1, 0.12), "S8": -1}


def dots(c, f, names, shown):
    for r in thirty():
        t, row = r["first_C"], ROWS.index(r["kind"])
        if row not in f.rows or not shown[0] <= t <= shown[1]:
            continue
        y = len(f.rows) - 1 - f.rows.index(row)
        p = f(t, y)
        colour = COLOUR[r["kind"]]
        solid = r["melts_C"] is not None
        # dry ice (-78.5) and ammonia (-78) share a place, so the ring of dry ice goes round the point
        c.circle(p, 0.17 if r["formula"] == "CO2" and names is LOW else 0.095, color=colour, fill=colour if solid else "white", width=1.1)
        s = names.get(r["formula"])
        if s:
            s, dx = s if isinstance(s, tuple) else (s, 0.0)
            c.label((p[0] + dx, p[1] + 0.07 * s), tex(r["formula"]), pos="above" if s > 0 else "below", gap=1.5, size="footnotesize", color=colour)


@figure("s14-12-melting-of-thirty", size=(FULL, 3.5), kind="graph",
        alt="Two graphs of the temperature at which the solid ends. In the upper one, from minus 300 to 4000 degrees Celsius, the ten molecular substances crowd under 200 degrees. "
            "The ionic ones run from 338 to 2852, the metals from minus 39 to 3410, the giant ones from 1410 to 3642. The lower graph enlarges minus 250 to 350 degrees.")
def melting(c):
    page(c, FULL, 3.5)
    top = Frame(c, (-300, 4000), (-0.5, 3.6), box=(1.15, 4.35, 12.2, 8.35))
    top.rows = [0, 1, 2, 3]
    top.axes("", "", xticks=[0, 1000, 2000, 3000, 4000], xticklabels=["0", "1000", "2000", "3000", "4000"], yticks=[], over=(0.3, 0))
    a, b = top(-250, -0.5), top(350, 3.6)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint("#6B7280", 0.88), layer=FILL)
    dots(c, top, NAMED, (-300, 4000))
    low = Frame(c, (-250, 350), (-0.5, 2.6), box=(1.15, 0.75, 12.2, 3.45))
    low.rows = [0, 2, 4]
    low.axes(r"t", "", "°C", xticks=[-200, -100, 0, 100, 200, 300], yticks=[], over=(0.3, 0))
    dots(c, low, LOW, (-250, 350))
    for f in (top, low):
        for k, row in enumerate(f.rows):
            y = f(f.xr[0], len(f.rows) - 1 - k)[1]
            if ROWS[row] == "between":
                c.text((0.6, y), "?", pos="center", color=COLOUR["between"])
            else:
                badge(c, 0.6, y, ROWS[row])
