"""F7, Chapter 10, fig:cmb-error-hybrid. One signal that four equal hybrids would give, and the two signals of methane."""

import numpy as np
from _f7_10 import DARK, SHADE, cross, hook, page

from chb.figlib import FULL, figure

SETS = [({17.0: 8}, "four equal hybrids: one price"), ({14.5: 6, 23.0: 2}, "measured: two prices")]


@figure("f7-10-error-hybrid-is-a-thing", size=(FULL, 2.2), kind="graph",
        alt="Two graphs of electrons over their price. At the left one single hill for eight electrons, with a cross and the words: four equal hybrids, one price. Its place on the axis is a guess. At the right a large hill for six electrons at 14.5 and a small one for two electrons at 23.0 electronvolts, with a hook and the words: measured, two prices.")
def hybrid(c):
    page(c, FULL, 2.2)
    for k, (peaks, words) in enumerate(SETS):
        x0, x1, y0 = 0.4 + 6.9 * k, 6.1 + 6.9 * k, 1.75

        def at(e, x0=x0, x1=x1):
            return x0 + (e - 10) / 17 * (x1 - x0)
        e = np.linspace(10.2, 26.8, 220)
        f = sum(n * np.exp(-(((e - p) / 0.95) ** 2)) for p, n in peaks.items())
        c.path([(at(e[0]), y0), *[(at(a), y0 + 0.33 * b) for a, b in zip(e, f, strict=True)], (at(e[-1]), y0)], closed=True, color=None, fill=SHADE)
        c.path([(at(a), y0 + 0.33 * b) for a, b in zip(e, f, strict=True)], color=DARK, width=1.5, dash="solid" if k else "dashed")
        c.arrow((x0, y0), (x1 + 0.15, y0), width=1.0)
        for p, n in peaks.items():
            c.text((at(p), y0 + 0.33 * n + 0.3), f"{n} electrons", size="small")
            c.text((at(p), y0 - 0.35), f"{p:.1f} eV" if k else "?", size="small")
        (hook if k else cross)(c, (x0 + 0.6, 0.55))
        c.text((x0 + 0.95, 0.55), words, pos="right", gap=0, size="small")
