"""E1, Chapter 12, fig:pil-spoon. The bucket with a spoon each two hours, each hour and each half hour. Half of the colour leaves in an hour."""

import numpy as np
from _e1 import page
from _e1_12 import ACTIVE, saw, teeth, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

END = 8
STEPS = ((2.0, "every two hours", 1.33), (1.0, "every hour", 2.0), (0.5, "every half hour", 3.41))


@figure("e1-12-spoon-each-hour", size=(FULL, 2.35), kind="graph",
        alt="Three graphs of spoons in the bucket against hours, with teeth like a saw. With a spoon every two hours the tops come near 1.33 and the level falls to a third. With a spoon every "
            "hour the tops come near 2. With a spoon every half hour they come near 3.41. A dashed line marks this height in each graph.")
def spoon(c):
    page(c, FULL, 2.35)
    for k, (step, t, line) in enumerate(STEPS):
        x = 0.75 + 4.3 * k
        f = ph.Frame(c, (0, END), (0, 4), box=(x, 0.95, x + 3.75, 4.75))
        f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8), yticks=(0, 1, 2, 3, 4), over=(0.12, 0.12))
        times = list(np.arange(0, END, step))
        pts = saw(times, [1] * len(times), END)
        limit = 1 / (1 - 0.5 ** step)
        assert round(limit, 2) == line and 0.93 * limit < max(p[1] for p in pts) < limit
        teeth(c, f, pts, color=ACTIVE, width=1.3)
        c.path([f(0, limit), f(END, limit)], color="ink", width=0.8, dash="dashed")
        c.text(f(0.25, limit), f"{limit:.2f}".rstrip("0").rstrip("."), pos="above right", gap=2, halo=True)
        words(c, x + 1.9, 5.3, "a spoon " + t)
        c.text((x + 3.85, 0.25), "hours", pos="left", gap=0)
    c.text((0.05, 5.75), "spoons in the bucket", pos="right", gap=0, color="mutedtext")
