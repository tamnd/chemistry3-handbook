"""O2, Chapter 6, fig:alp-chooser. One base, one C-H acid, and the share of enolate. interactive/enolate-base-chooser has the other pairs."""

from _o2 import CENTRE, page, tint
from _o2_01 import say
from _o2_06 import PKA, axis, share

from chb.figlib import FULL, figure

H = 2.25
BASE, ACID = PKA["ethanol"][0], PKA["ethanal"][0]


@figure("o2-06-enolate-base-chooser", size=(FULL, H), aspect="auto", kind="graph",
        alt="A scale of acid numbers from 5 to 40. A blue mark for the base ethoxide stands at 15.9, a teal mark for the C-H acid ethanal at 16.7. Under it a bar from 0 to 100 percent is filled to 28 percent: the share of enolate.")
def chooser(c):
    page(c, FULL, H)
    at = lambda v: 0.7 + (v - 5) * 0.35
    y = 3.35
    axis(c, at(5), at(40), y, range(5, 41, 5), at)
    c.path([(at(BASE), y + 0.55), (at(BASE) - 0.16, y + 0.85), (at(BASE) + 0.16, y + 0.85)], color="ink", width=0.7, closed=True, fill="#1D4ED8")
    c.segment((at(BASE), y), (at(BASE), y + 0.55), color="#1D4ED8", width=1.0)
    c.circle((at(ACID), y + 0.18), 0.13, color="ink", width=0.7, fill=CENTRE)
    say(c, at(BASE) - 0.35, y + 1.15, "base: ethoxide, 15.9", "#1D4ED8", "left")
    say(c, at(ACID) + 0.35, y + 0.35, "C−H acid: ethanal, 16.7", CENTRE, "right")
    say(c, at(22.5), y - 0.85, "acid number", "mutedtext")
    x0, x1, s = 3.4, 12.9, share(BASE - ACID)
    c.rounded_rect(x0, 0.95, x1, 1.45, 0.04, color=None, fill=tint("#6B7280", 0.82))
    c.rounded_rect(x0, 0.95, x0 + s * (x1 - x0), 1.45, 0.04, color=None, fill=CENTRE)
    c.rounded_rect(x0, 0.95, x1, 1.45, 0.04, color="ink", width=0.7)
    say(c, x0 - 0.2, 1.2, "share of enolate", pos="left")
    say(c, x0 + s * (x1 - x0) + 0.15, 1.2, f"{100 * s:.0f} \\%", pos="right")
    say(c, (x0 + x1) / 2, 0.4, rf"\(K = 10^{{{BASE} - {ACID}}} = 10^{{{BASE - ACID:.1f}}}\)")
