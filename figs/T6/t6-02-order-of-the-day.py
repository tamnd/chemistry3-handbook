"""T6, Chapter 2, fig:rfd-order-of-the-day. The measured rate over the true rate for six runs with a loss of 4 percent for each run, in two orders of the concentrations."""

import math

from _t6 import RIGHT, TANK, WRONG, mol, page, plot, says, words
from _t6_02 import bar, line, same

from chb.figlib import FULL, figure


@figure("t6-02-order-of-the-day", size=(FULL, 3.4), kind="graph",
        alt="Two rows of six bars in the order of the day. In both rows the bars fall from 1.00 to 0.82. In the upper row the "
            "concentrations under the bars rise from 0.2 to 1.2, and the order found is 0.89. In the lower row they are mixed, and "
            "the order found is 0.98.")
def views(c):
    page(c, FULL, 3.4)
    for y0, seq, want, name in ((5.1, (0.2, 0.4, 0.6, 0.8, 1.0, 1.2), 0.89, "from low to high"), (1.3, (0.8, 0.2, 1.2, 0.6, 0.4, 1.0), 0.98, "mixed")):
        s, _, _ = line([(math.log(v), math.log(v * 0.96 ** i)) for i, v in enumerate(seq)])
        same(s, want, 2)
        at = plot(c, (1.5, y0, 9.3, y0 + 2.2), (0, 6), (0, 1.1), (), (0, 0.5, 1), "", "measured over true" if y0 > 3 else "", ytick=lambda v: f"{v:g}")
        for i, v in enumerate(seq):
            bar(c, *at(i + 0.2, 0), *at(i + 0.8, 0.96 ** i), TANK, share=0.85 - 0.5 * v / 1.2)
            words(c, at(i + 0.5, 0)[0], y0 - 0.32, f"{v:.1f}")
        words(c, 9.9, y0 + 1.75, name, pos="right")
        words(c, 9.9, y0 + 1.1, f"order found: {want:.2f}", pos="right", colour=WRONG if want < 0.95 else RIGHT)
        words(c, 9.9, y0 + 0.65, "true order: 1", pos="right", colour="mutedtext")
    words(c, 5.4, 0.5, "concentration of the run, mol/L", colour="mutedtext")
    says(c, 13.2, 0.35, "computed")
