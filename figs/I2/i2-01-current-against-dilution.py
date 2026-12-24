"""I2, Chapter 1, fig:wer-dilution. The conductivity of five salts at up to five dilutions, from the data set."""

import math

from _i2_01 import f, page, readings

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
SALTS = (("Chlorid der Base von Drechsel", "[Pt(NH3)6]Cl4", "5 ions", "#7C3AED"), ("Luteokobaltbromid", "[Co(NH3)6]Br3", "4 ions", "#B45309"),
         ("Kaliumplatochlorid", "K2[PtCl4]", "3 ions", "#BE123C"), ("Bromopurpureokobaltbromid", "[CoBr(NH3)5]Br2", "3 ions", "#0E7490"),
         ("Karbonatotetraminkobaltbromid", "[Co(CO3)(NH3)4]Br", "2 ions", "#334155"))
LITRES = (125, 250, 500, 1000, 2000)


@figure("i2-01-current-against-dilution", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A graph of the molar conductivity against the litres for one mole, 125 to 2000. Five lines climb a little to the right and do not "
            "cross. From above: the platinum salt with five ions, 433 to 554; the yellow bromide with four ions, 344 to 442; potassium "
            "tetrachloridoplatinate and the purple bromide with three ions, both between 230 and 280; the carbonate bromide with two ions, 99 to 112.")
def current_against_dilution(c):
    page(c, FULL, 3.2)
    g = ph.Frame(c, (0, 4), (0, 600), box=(1.3, 1.15, 8.9, 7.5))
    g.axes("", "", "", "", xticks=range(5), xticklabels=[str(v) for v in LITRES], yticks=range(0, 601, 100), over=0.2)
    still, _ = readings()
    before = None
    for name, formula, ions, hue in SALTS:
        data = still[name, ""]
        xs, ys = [math.log2(v / 125) for v in sorted(data)], [data[v] for v in sorted(data)]
        assert ys == sorted(ys) and (before is None or all(before.get(v, 1e9) > data[v] for v in data)), name
        before = data
        g.curve((xs, ys), color=hue)
        for x, y in zip(xs, ys, strict=True):
            g.point(x, y, color=hue)
        level = {"Kaliumplatochlorid": 22, "Bromopurpureokobaltbromid": -22}.get(name, 0)
        c.text(g(4, ys[-1] + level) + (0.25, 0), f(formula) + ", " + ions, pos="right", gap=0, color=hue)
    c.text((5.1, 0.3), "litres of water for one mole (each step doubles it)", gap=0)
    c.text((1.35, 7.85), r"$\mu$, in the unit of 1893", pos="right", gap=0)
