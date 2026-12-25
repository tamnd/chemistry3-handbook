"""F7, Chapter 14, fig:flx-wind. An umbrella that turns over."""

import numpy as np
from _f7_14 import DARK, TURN, page

from chb.figlib import FULL, figure


@figure("f7-14-umbrella-in-the-wind", size=(FULL, 2.2), kind="drawing",
        alt="Three pictures of an umbrella on its stick. Before the gust the cloth hangs down round the stick. In the middle the cloth is flat. After the gust it points up like a cup. Arrows show the wind from below.")
def umbrella(c):
    page(c, FULL, 2.2)
    x = np.linspace(-1.5, 1.5, 41)
    for k, (bend, words) in enumerate(((0.95, "before"), (0.0, "in the middle"), (-0.95, "after"))):
        m, y = 2.35 + 4.4 * k, 3.35 + 0.35 * bend
        c.path([(m, y), (m, 1.35), (m + 0.06, 1.12), (m + 0.24, 1.08), (m + 0.34, 1.28)], color=DARK, width=2.4)
        top = [(m + a, y - bend * (a / 1.5) ** 2) for a in x]
        if bend:
            c.path(top, closed=True, color=None, fill="#A9C0F2", opacity=0.55)
        for a in (-1.5, -0.75, 0.75, 1.5):
            if bend:
                c.segment((m, y), (m + a, y - bend * (a / 1.5) ** 2), color=DARK, width=0.7)
        c.path(top, color=TURN, width=3.0)
        c.circle((m, y + 0.03), 0.07, color=None, fill=DARK)
        c.text((m, 0.45), words, size="small")
        if k < 2:
            for a in (-0.95, 0.95):
                c.arrow((m + a, 1.35), (m + a, 2.2), color="muted", width=1.4)
            c.arrow((m + 1.95, 3.2), (m + 2.55, 3.2), width=1.4)
