"""A1, Chapter 6, fig:act-rules. Three rules and the measured values of table salt."""

from _a1_06 import ONE, STRUT, THREE, TWO, W, davies, dot, guntelberg, limiting, measured, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-06-rules-and-data", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="The activity coefficient of table salt from 0 to 3 mol/kg. Dots fall to 0.655 at 1.2 and rise slowly to 0.71 at 3. The limiting law falls below 0.2. The rule with one correction falls "
            "to 0.48. The rule of Davies turns at 0.4 and leaves the picture at the top.")
def rules(c):
    page(c, FULL, 2.85)
    f = ph.Frame(c, (0, 3), (0, 1.2), box=(1.4, 1.15, W - 3.1, 6.3))
    f.axes("", "", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), xticklabels=("0", "0.5", "1", "1.5", "2", "2.5", "3"), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1, 1.2),
           yticklabels=("0", "0.2", "0.4", "0.6", "0.8", "1.0", "1.2"), grid=True)
    c.text((5.9, 0.3), STRUT + "ionic strength in mol/kg", color="mutedtext")
    c.text((1.4, 6.75), r"$\gamma_\pm$", pos="right", gap=0)
    xs = [3 * (k / 200) ** 2 for k in range(201)]
    for rule, ink in ((davies, ONE), (guntelberg, THREE), (limiting, TWO)):
        way = [(x, rule(1, x)) for x in xs if rule(1, x) <= 1.2]
        c.path(f.pts(*zip(*way, strict=True)), color=ink, width=1.6)
    for m, g in zip(*measured("nacl"), strict=True):
        if m <= 3:
            dot(c, *f(m, g), "ink", 0.09)
    c.text(f(2.1, 1.09), STRUT + "Davies", pos="left", color=ONE, gap=4)
    c.text(f(3, 0.714), STRUT + "table salt", pos="right")
    c.text(f(3, guntelberg(1, 3)), STRUT + r"with $1 + \sqrt{I}$ only", pos="right", color=THREE)
    c.text(f(3, limiting(1, 3)), STRUT + "limiting law", pos="right", color=TWO)
