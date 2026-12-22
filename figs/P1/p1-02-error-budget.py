"""P1, Chapter 2, fig:mol-error-budget. How far each reading moves the result, and all of them together."""

import json
import math
from pathlib import Path

from _p1_02 import EURO1, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SHARE = json.loads(Path("sims/P1/battery-mole/out/summary.json").read_text())["budget_percent"]
ROWS = (("volume", "volume, 0.1 mL in 4.8"), ("current", "current, 2 percent"), ("temperature", "temperature, 2 K"),
        ("pressure", "pressure, 1 kPa"), ("time", "time, 2 s in 600"))
assert abs(math.sqrt(sum(SHARE[k] ** 2 for k, _ in ROWS)) - SHARE["all"]) < 0.002


@figure("p1-02-error-budget", size=(FULL, 2.4), kind="graph",
        alt="Five bars for the part of each reading in the error of the result: volume 2.1 percent, current 2.0, "
            "temperature 1.1, pressure 1.0 and time 0.3. Below a line, a darker bar for all together has 3.3 percent.")
def error_budget(c):
    k, h = 2.5, 0.56
    f = ph.Frame(c, (0, 4), (0, 1), box=(0, -0.35, 4 * k, 5.75))
    for t in range(5):
        c.segment(f(t, 0), f(t, 1), color="light", width=0.5)
        c.label(f(t, 0), str(t), pos="below", size="footnotesize", tick=True)
    c.text((2 * k, -1.1), "percent of the result")
    for i, (name, words) in enumerate((*ROWS, ("all", "all together"))):
        y = 5.0 - 0.9 * i - (0.25 if name == "all" else 0)
        x = k * SHARE[name]
        c.polygon([(0, y), (x, y), (x, y + h), (0, y + h)], color=EURO1, width=0.8,
                  fill=tint(EURO1, 0.25 if name == "all" else 0.65))
        c.text((-0.1, y + h / 2), words, pos="left")
        c.text((x + 0.05, y + h / 2), f"{SHARE[name]:.1f}", pos="right")
    c.segment((-4.5, 1.2), (4 * k, 1.2), color="muted", width=0.6)
    c.segment((0, -0.35), (0, 5.75), width=0.8)
