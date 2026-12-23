"""A1, Chapter 6, fig:act-idle. A silver ion as the crossed-out equation shows it, and the same ion among potassium and nitrate."""

import numpy as np
from _a1_01 import places
from _a1_06 import STRUT, WRONG, ion, page, panel

from chb.figlib import FULL, figure


@figure("a1-06-error-salt-is-idle", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left: a silver ion and a chloride ion alone, and under them potassium and nitrate crossed out. Right: the same two ions in a crowd of pale potassium and nitrate ions, more minus ions near the "
            "silver ion.")
def idle(c):
    page(c, FULL, 2.2)
    panel(c, 0.1, 0.75, 6.5, 4.95)
    panel(c, 6.9, 0.75, 13.36, 4.95)
    c.text((3.3, 5.3), STRUT + "what the equation shows")
    c.text((10.13, 5.3), STRUT + "what is in the glass")
    for x0 in (1.9, 8.75):
        ion(c, x0, 3.35, 1, 0.33, width=1.6)
        ion(c, x0 + 2.8, 3.35, -1, 0.33, width=1.6)
        c.text((x0, 2.75), r"$\mathrm{Ag^+}$")
        c.text((x0 + 2.8, 2.75), r"$\mathrm{Cl^-}$")
    for x, word in ((1.9, r"$\mathrm{K^+}$"), (4.7, r"$\mathrm{NO_3^-}$")):
        c.text((x, 1.5), word, color="mutedtext")
        c.segment((x - 0.3, 1.12), (x + 0.3, 1.88), color=WRONG, width=0.9)
    free = lambda x, y: all(np.hypot(x - a, y - b) > 0.6 for a, b in ((8.75, 3.35), (11.55, 3.35))) and all(abs(x - a) > 0.62 or abs(y - 2.75) > 0.42 for a in (8.75, 11.55))
    spots = places(24, free, (7.15, 1.0, 13.1, 4.7), 0.6, 9)
    near = sorted(spots, key=lambda p: np.hypot(p[0] - 11.55, p[1] - 3.35) - np.hypot(p[0] - 8.75, p[1] - 3.35))
    signs = {p: 1 if k < 12 else -1 for k, p in enumerate(near)}
    for k in (2, 7, 10):                 # a mean surplus is small: three pairs stand on the other side
        signs[near[k]], signs[near[23 - k]] = -1, 1
    for (x, y), z in signs.items():
        ion(c, x, y, z, 0.19, faint=True, width=0.6)
    c.text((3.3, 0.35), STRUT + "who changes partners", color="mutedtext")
    c.text((10.13, 0.35), STRUT + "who stands near", color="mutedtext")
