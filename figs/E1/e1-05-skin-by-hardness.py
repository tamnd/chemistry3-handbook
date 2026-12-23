"""E1, Chapter 5, fig:tea-hardness. The strength of the skin on black tea against the hardness of the water (Giacomin and co-authors 2023)."""

from _e1_05 import BROWN, page, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DATA = {50: 0.02, 100: 0.1, 200: 0.7}          # hardness in mg of calcium carbonate for a litre, stiffness of the film in Pa m


@figure("e1-05-skin-by-hardness", size=(FULL, 2.2), kind="graph",
        alt="Stiffness of the skin in pascal metres against the hardness of the water in milligrams per litre. At 0 no skin was measured. At 50 it is 0.02, at 100 it is 0.1 and at 200 it is 0.7.")
def hardness(c):
    page(c, FULL, 2.2)
    f = ph.Frame(c, (0, 220), (0, 0.8), box=(1.1, 0.85, 8.6, 4.7))
    f.axes("", "", xticks=(0, 50, 100, 150, 200), yticks=(0, 0.2, 0.4, 0.6, 0.8))
    say(c, 1.3, 5.25, "stiffness of the skin, in pascal metres", pos="right")
    say(c, 8.95, 0.85, "mg of calcium carbonate", pos="right")
    say(c, 8.95, 0.43, "for a litre", pos="right")
    c.path([f(x, y) for x, y in DATA.items()], color=BROWN, width=1.0, dash="dashed")
    for x, y in DATA.items():
        c.circle(f(x, y), 0.12, color=BROWN, width=0.8, fill=BROWN)
        say(c, f(x, 0)[0] - 0.22 if x == 200 else f(x, 0)[0], f(0, y)[1] + (0 if x == 200 else 0.35), f"{y:g}", pos="left" if x == 200 else "center")
    c.circle(f(0, 0), 0.12, color=BROWN, width=1.2, fill="white")
    c.segment((1.2, 1.0), (1.75, 2.45), color="muted", width=0.6)
    say(c, 1.35, 2.75, "pure water, no skin", pos="right")
