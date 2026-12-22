"""S13, Chapter 12, fig:dec-two-sums. An alpha decay and a beta decay, with the sum of the top line and of the bottom line."""

from _s13 import page
from _s13_12 import ALPHA, BETA

from chb.figlib import FULL, figure

ROWS = (("Ac", 227, 89, "Fr", 223, 87, "He", 4, 2, ALPHA, "actinium-227 loses an alpha particle"),
        ("Fr", 223, 87, "Ra", 223, 88, "e", 0, -1, BETA, "francium-223 loses a beta particle"))
for _r in ROWS:
    assert _r[1] == _r[4] + _r[7] and _r[2] == _r[5] + _r[8]


@figure("s13-12-two-sums", size=(FULL, 2.55), kind="drawing",
        alt="Two decays in signs. Actinium with 227 at the top and 89 at the bottom gives francium with 223 and 87, and helium with 4 "
            "and 2. Beside it stand the sums 227 is 223 plus 4, and 89 is 87 plus 2. Francium with 223 and 87 gives radium with 223 "
            "and 88, and an electron with 0 and minus 1. The sums are 223 is 223 plus 0, and 87 is 88 minus 1.")
def sums(c):
    page(c, FULL, 2.55)
    for y, (s0, a0, z0, s1, a1, z1, s2, a2, z2, colour, words) in zip((4.5, 1.15), ROWS, strict=True):
        c.text((0.3, y + 1.45), words, pos="right", color=colour)
        for x, s, a, z in ((1.0, s0, a0, z0), (3.9, s1, a1, z1), (6.7, s2, a2, z2)):
            c.label((x - 0.02, y), rf"\mathrm{{{s}}}", pos="right", size="Large", gap=0)
            c.label((x - 0.02, y + 0.42), str(a), pos="left", gap=0)
            c.label((x - 0.02, y - 0.42), str(z), pos="left", gap=0)
        c.arrow((2.2, y), (2.95, y), color="ink", width=1.0)
        c.label((5.6, y), "+", pos="center", size="Large")
        last = f"+ {z2}" if z2 >= 0 else f"- {-z2}"
        c.text((8.3, y + 0.42), "top", pos="right", size="footnotesize", color="muted")
        c.label((9.6, y + 0.42), f"{a0} = {a1} + {a2}", pos="right")
        c.text((8.3, y - 0.42), "bottom", pos="right", size="footnotesize", color="muted")
        c.label((9.6, y - 0.42), f"{z0} = {z1} {last}", pos="right")
    c.segment((0.3, 3.25), (13.0, 3.25), color="light", width=0.6)
