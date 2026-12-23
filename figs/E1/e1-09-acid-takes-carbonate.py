"""E1, Chapter 9, fig:scl-acid. Three moments at the edge of the crust when an acid comes."""

from _e1 import page, water
from _e1_09 import calcium, carbonate, crystal, gas, proton

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ch.equation({"CaCO3": 1, "H^+": 2}, {"Ca^2+": 1, "CO2": 1, "H2O": 1})


@figure("e1-09-acid-takes-carbonate", size=(FULL, 2.35), kind="particles",
        alt="Three pictures of the edge of a crystal in water. First: two hydrogen ions come to a carbonate ion at the corner. Second: the "
            "carbonate has gone, and one molecule of carbon dioxide and one of water stand in its place. Third: the carbon dioxide "
            "rises, and the calcium ion beside the gap swims away. The crystal has lost one pair.")
def acid(c):
    page(c, FULL, 2.35)
    for k, words in enumerate(("two hydrogen ions come", "the carbonate falls apart", "gas rises, calcium leaves")):
        x = 0.1 + 4.6 * k
        water(c, x, 0.1, x + 4.05, 4.9)
        c.text((x + 2.0, 5.55), f"{k + 1}. {words}")
        out = {0: (), 1: ((3, 2),), 2: ((3, 2), (2, 2))}[k]
        crystal(c, x + 0.45, 0.5, 5, 2)
        for i in range(4):
            if (i, 2) not in out:
                (calcium if i % 2 == 0 else carbonate)(c, (x + 0.45 + 0.74 * i, 0.5 + 0.74 * 2))
        q = (x + 0.45 + 0.74 * 3, 1.98)
        if k == 0:
            for p in ((q[0] + 0.55, 3.0), (q[0] - 0.35, 3.3)):
                proton(c, p)
                c.arrow((p[0] - 0.35 * (p[0] - q[0]), p[1] - 0.35), (q[0] + 0.3 * (p[0] - q[0]), q[1] + 0.42), color="muted", width=0.9)
        elif k == 1:
            gas(c, (q[0] - 0.1, 2.95), 0.24, 15)
            ch.molecule(c, (q[0] + 0.7, 2.2), "H2O", r=0.24, turn=0, show="none")
        else:
            gas(c, (q[0] - 0.3, 4.35), 0.24, 15)
            c.arrow((q[0] - 0.25, 2.9), (q[0] - 0.3, 3.95), color="muted", width=0.9)
            calcium(c, (x + 1.1, 3.35))
            c.arrow((x + 1.75, 2.15), (x + 1.35, 2.9), color="muted", width=0.9)
            ch.molecule(c, (q[0] + 0.55, 2.6), "H2O", r=0.24, turn=40, show="none")
