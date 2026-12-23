"""A1, Chapter 10, fig:bee-two-forms. The spectra of the two forms of an invented dye, and the share of the acid form when the dye is thinned."""

import numpy as np
from _a1_10 import ANALYTE, STRUT, W, WRONG, hump, page, share_acid

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NM = np.linspace(380, 700, 641)
HA, ION = 1.0 * hump(NM, 460, 40), 0.85 * hump(NM, 590, 42)
mid = (NM > 460) & (NM < 590)
CROSS = NM[mid][np.argmin(abs(HA - ION)[mid])]
CONC = np.logspace(-6, -3, 120)
assert [round(100 * share_acid(c)) for c in (1e-4, 1e-5)] == [73, 38]
assert ION[abs(NM - 460) < 0.1][0] < 0.002


@figure("a1-10-dye-in-two-forms", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Left, two bands: HA with its top at 460 nm and the ion with its top at 590 nm. They cross near 527 nm. Right, the share of HA against the concentration on a scale of "
            "tens: 73 percent at 10 to the minus 4 mol/L and 38 percent at 10 to the minus 5.")
def forms(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (380, 700), (0, 1.15), box=(0.35, 1.35, 6.1, 6.7))
    f.axes("", "", "", "", xticks=(400, 500, 600, 700), xticklabels=("400", "500", "600", "700"), yticks=(), yticklabels=())
    f.curve((NM, HA), color=ANALYTE, width=2.2)
    f.curve((NM, ION), color=WRONG, width=2.2)
    p = f(CROSS, HA[NM == CROSS][0])
    c.circle(p, 0.11, fill="ink", color=None)
    c.arrow((p[0], f(400, 0.95)[1]), (p[0], p[1] + 0.2), color="muted", width=0.9)
    c.text(f(538, 1.05), STRUT + "crossing point")
    c.text(f(460, 1.08), STRUT + "HA", color=ANALYTE)
    c.text(f(628, 0.88), STRUT + "$A^-$".replace("A", r"\mathrm{A}"), color=WRONG)
    c.text((6.1, 0.35), STRUT + "wavelength in nm", pos="left", color="mutedtext")
    c.text((0.2, 7.1), STRUT + "absorbance", pos="right", color="mutedtext")
    g = ph.Frame(c, (-6, -3), (0, 100), box=(8.0, 1.35, W - 0.35, 6.7))
    g.axes("", "", "", "", xticks=(-6, -5, -4, -3), xticklabels=("$10^{-6}$", "$10^{-5}$", "$10^{-4}$", "$10^{-3}$"), yticks=(0, 50, 100), yticklabels=("0", "50", "100"), grid=True)
    g.curve((np.log10(CONC), [100 * share_acid(v) for v in CONC]), color=ANALYTE, width=2.2)
    for x, share in ((-4, 73), (-5, 38)):
        q = g(x, 100 * share_acid(10.0 ** x))
        c.circle(q, 0.11, fill=ANALYTE, color=None)
        c.text((q[0] + (0.2 if x == -5 else -0.2), q[1] + (-0.3 if x == -5 else 0.3)), STRUT + str(share) + r"\,\%", pos="right" if x == -5 else "left", color=ANALYTE)
    c.text((W - 0.35, 0.35), STRUT + "dye in mol/L", pos="left", color="mutedtext")
    c.text((7.2, 7.1), STRUT + "share of HA, percent", pos="right", color="mutedtext")
