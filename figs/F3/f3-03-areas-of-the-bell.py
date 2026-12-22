"""F3, Chapter 3, fig:sca-areas-of-the-bell. The shares within one, two and three standard deviations."""

import numpy as np
from _f3_03 import SPREAD, bell, tint, within

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WORDS = {1: "68 percent", 2: "95 percent", 3: "99.7 percent"}
assert [round(100 * within(k)) for k in (1, 2)] == [68, 95] and round(100 * within(3), 1) == 99.7


@figure("f3-03-areas-of-the-bell", size=(FULL, 2.0), panels=3, cols=3, aspect="auto", kind="graph",
        alt="The bell curve three times. The dark area reaches one standard deviation to each side and holds 68 percent. "
            "With two standard deviations it holds 95 percent, and with three it holds 99.7 percent.")
def areas_of_the_bell(cs):
    for c, k in zip(cs, (1, 2, 3), strict=True):
        f = ph.Frame(c, (-3.8, 3.8), (0, 0.46))
        labels = {0: r"\bar{x}", -k: "-s" if k == 1 else f"-{k}s", k: "+s" if k == 1 else f"+{k}s"}
        f.axes("", "", xticks=sorted(labels), xticklabels=[labels[t] for t in sorted(labels)], yticks=[], grid=False,
               over=(0.05, 0.0))
        xs = np.linspace(-k, k, 81)
        c.polygon([f(-k, 0), *(f(x, bell(x)) for x in xs), f(k, 0)], fill=tint(SPREAD, 0.55), color=SPREAD, width=0.4)
        f.curve(bell, -3.7, 3.7, color="ink", width=1.2)
        c.text(f(0, 0.43), WORDS[k], pos="above", gap=0, color=SPREAD)
        c.caption = ("within one $s$", "within two $s$", "within three $s$")[k - 1]
