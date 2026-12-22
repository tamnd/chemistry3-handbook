"""P1, Chapter 7, fig:per-deeper-and-deeper. The 1s level of some elements, drawn to scale."""

from _p1_07 import ACC, LEVELS

from chb.figlib import WIDE, figure
from chb.figlib import elements as el

S = 1.15 / 1000
PICK = ("H", "C", "O", "Ne", "Na", "Al", "S", "Ar")


@figure("p1-07-deeper-and-deeper", size=(WIDE, 2.8), kind="energy-profile",
        alt="The 1s level of eight elements as lines under a common edge, drawn to scale. Hydrogen at 13.6 eV is not to be "
            "told from the edge. Neon is at 870 eV and argon at 3206 eV.")
def deeper(c):
    c.segment((0, 0), (9.2, 0), width=0.8, dash="dashed", color="muted")
    c.text((9.3, 0), "free", pos="right")
    for i, s in enumerate(PICK):
        e, x = LEVELS[s]["1s"][0], 0.3 + 1.12 * i
        c.segment((x, -e * S), (x + 0.8, -e * S), width=2.0, color=ACC)
        c.segment((x + 0.4, 0), (x + 0.4, -e * S), width=0.5, color="muted")
        c.label((x + 0.4, 0.05), rf"_{{{el.element(s).number}}}\mathrm{{{s}}}", pos="above", gap=3)
        c.label((x + 0.4, -e * S), f"{e:.0f}" if e >= 100 else f"{e:.1f}", pos="below", gap=3, size="footnotesize")
    c.text((0.3, -3.0), "depth of 1s in eV", pos="right")
    c.text((0.3, -3.45), "drawn to scale", pos="right")
    c.view(-0.2, 10.4, -4.15, 0.6)
