"""S13, Chapter 6, fig:tea-saw-of-36. The price of the first electron for the first 36 elements, from the table of 1958."""

from _s13 import page
from _s13_06 import FIRST, SYMBOL

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NAMED = {1: "below", 2: "above", 3: "below", 6: "left", 8: "below", 10: "above", 11: "below", 14: "below right", 18: "above", 19: "below", 26: "above", 30: "above",
         31: "below", 36: "above"}


@figure("s13-06-saw-of-36", size=(FULL, 3.1), kind="graph",
        alt="The price of the first electron against the proton number from 1 to 36. The line goes up and falls again like a saw. It "
            "falls from 24.6 at helium to 5.4 at lithium, climbs to 21.6 at neon, falls to 5.1 at sodium, climbs to 15.8 at argon and "
            "falls to 4.3 at potassium. After that it stays low for ten elements and climbs to 14.0 at krypton.")
def saw(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 37), (0, 27), box=(1.1, 1.3, 12.9, 7.0))
    f.axes("", r"\text{Price of the first electron}", "", "eV", xticks=(1, 5, 10, 15, 20, 25, 30, 35), yticks=range(0, 26, 5), grid=True)
    zs = range(1, 37)
    f.curve((list(zs), [FIRST[z] for z in zs]), width=1.1)
    for z in zs:
        c.point(f(z, FIRST[z]), r=1.9, color="accent")
    for z, pos in NAMED.items():
        c.label(f(z, FIRST[z]), rf"\mathrm{{{SYMBOL[z]}}}", pos=pos, size="footnotesize", gap=3.5)
    c.text((7.0, 0.35), "Proton number")
