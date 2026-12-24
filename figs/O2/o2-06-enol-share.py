"""O2, Chapter 6, fig:alp-enol-share. The share of enol in seven surroundings, and ethanal. interactive/enol-share shows one at a time."""

import math

from _o2 import page
from _o2_01 import say
from _o2_06 import ENOL, ENOL_INK, ROOM, RT10, axis

from chb.figlib import FULL, figure

H = 3.1
ROWS = [(name, k) for name, k in ROOM.items()] + [("ethanal in water", ENOL["ethanal"])]


@figure("o2-06-enol-share", size=(FULL, H), aspect="auto", kind="graph",
        alt="Eight bars from 0 to 100 percent. Pentane-2,4-dione in cyclohexane 98 percent enol, as a gas 92, in toluene 91, in tetrahydrofuran 88, in deuterated chloroform 85, in dimethyl sulfoxide 67, in water 19. Ethanal in water has no bar that can be seen: 0.00006 percent. Beside each bar stands the energy.")
def bars(c):
    page(c, FULL, H)
    at = lambda v: 3.6 + 0.066 * v
    say(c, 0.05, 7.4, r"\textbf{pentane-2,4-dione}", pos="right")
    say(c, at(0), 7.4, "share of enol", ENOL_INK, "right")
    say(c, 13.3, 7.4, "energy, kJ/mol", "mutedtext", "left")
    for k, (name, const) in enumerate(ROWS):
        y = 6.75 - 0.68 * k - (0.3 if k == 7 else 0)
        s = 100 * const / (1 + const)
        say(c, 3.4, y, name.replace("CDCl3", "deuterated chloroform"), pos="left")
        c.rounded_rect(at(0), y - 0.2, at(100), y + 0.2, 0.03, color="light", width=0.7, fill="white")
        if s > 1:
            c.rounded_rect(at(0), y - 0.2, at(s), y + 0.2, 0.03, color=None, fill=ENOL_INK)
            say(c, at(s) - 0.12, y, f"{s:.0f} \\%", "white", "left")
        else:
            say(c, at(0) + 0.12, y, "0.00006 \\%: no bar to be seen", ENOL_INK, "right")
        g = -RT10 * math.log10(const)
        say(c, 12.6, y, f"{g:+.1f}".replace("-", "\u2212"), "mutedtext", "left")
    axis(c, at(0), at(100), 1.0, range(0, 101, 20), at, lambda v: f"{v} \\%")
