"""P7, Chapter 11, fig:imp-read-the-circle. Three numbers from one arc."""

import math

from _p7 import CATION, OXIDIZED, page
from _p7_11 import WATER, circuit, say

from chb.figlib import FULL, figure


@figure("p7-11-read-the-circle", size=(FULL, 2.35), kind="drawing",
        alt="Left: a half circle over a level axis. A brace from the corner to its left foot is the resistance of the liquid, a brace under its base is the resistance of the step, and the frequency at its top gives the layer. "
            "Right: the circuit with the same three colours.")
def read(c):
    page(c, FULL, 2.35)
    x0, y0, r = 0.8, 1.75, 2.35
    left = x0 + 1.5
    m = left + r
    c.arrow((x0, y0), (x0, 5.3), width=0.8)
    c.arrow((x0, y0), (left + 2 * r + 0.9, y0), width=0.8)
    say(c, (x0, 5.3), "$-Z''$", pos="above", gap=2)
    say(c, (left + 2 * r + 0.75, y0), "$Z'$", pos="above", gap=4)
    c.curve([(m + r * math.cos(a * math.pi / 90), y0 + r * math.sin(a * math.pi / 90)) for a in range(91)], width=1.6)
    for a, b, words, ink in ((x0, left, r"$R_\mathrm{s}$", WATER), (left, left + 2 * r, r"$R_\mathrm{ct}$", OXIDIZED)):
        c.path([(a + 0.04, y0 - 0.35), (b - 0.04, y0 - 0.35)], color=ink, width=1.6, arrow="<->")
        say(c, ((a + b) / 2, y0 - 0.4), words, pos="below", color=ink, gap=3)
    for x in (left, left + 2 * r):
        c.segment((x, y0), (x, y0 - 0.55), color="muted", width=0.6)
    c.circle((m, y0 + r), 0.09, color=CATION, fill=CATION, width=0.5)
    say(c, (m, y0 + r), r"$2\pi\nu\,R_\mathrm{ct}C_\mathrm{d} = 1$", pos="above", color=CATION, gap=6)
    a, b, s = circuit(c, 8.3, 13.0, 3.2, rise=0.95, inks=(WATER, CATION, OXIDIZED))
    say(c, (a[0], a[1] + 0.15), r"$R_\mathrm{s}$", pos="above", color=WATER, gap=3)
    say(c, (b[0], b[1] + 0.25), r"$C_\mathrm{d}$", pos="above", color=CATION, gap=3)
    say(c, (s[0], s[1] - 0.15), r"$R_\mathrm{ct}$", pos="below", color=OXIDIZED, gap=3)
