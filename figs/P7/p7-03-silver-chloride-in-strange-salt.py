"""P7, Chapter 3, fig:com-silver-chloride-in-strange-salt. The solubility of silver chloride in the water of two other salts."""

from _p7 import STRUT, page
from _p7_03 import gamma, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

XS = [0.02 * (k / 150) ** 2 for k in range(1, 151)]
assert round(100 / gamma(0.01, 0.5) - 100, 1) == 10.6 and round(100 / gamma(0.03, 0.5) - 100, 1) == 17.2


@figure("p7-03-silver-chloride-in-strange-salt", size=(FULL, 2.7), kind="graph",
        alt="The solubility, 1 in clean water, against the molality of the strange salt from 0 to 0.02 mol/kg. The curve of potassium nitrate has 1.106 at "
            "0.010 and the dashed curve of sodium sulfate 1.172. Both rise steeply at first and then more slowly.")
def more(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 0.02), (1, 1.25), box=(1.6, 1.35, 10.6, 5.8))
    f.axes("", "", "", "", xticks=(0, 0.005, 0.01, 0.015, 0.02), yticks=(1, 1.05, 1.1, 1.15, 1.2, 1.25), over=0.15)
    names(c, f, "molality of the strange salt, mol/kg", "solubility, compared with clean water", down=0.85, up=0.25)
    for q, dash, ink, words in ((1, "solid", "accent", "KNO_3"), (3, "dashed", "ink", "Na_2SO_4")):
        ys = [1 / gamma(q * x, 0.5) for x in XS]
        f.curve(([0, *XS], [1, *ys]), dash=dash, color=ink, width=1.5)
        at = f(0.01, 1 / gamma(q * 0.01, 0.5))
        c.circle(at, 0.075, color=ink, fill=ink)
        c.text(at, f"{1 / gamma(q * 0.01, 0.5):.3f}", pos="below right", gap=2)
        c.label(f(0.0203, ys[-1]), r"\mathrm{" + words + "}", pos="right", color=ink, gap=2)
