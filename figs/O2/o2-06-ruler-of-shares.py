"""O2, Chapter 6, fig:alp-ruler. The two paper strips of the home lab, set for ethoxide: 1 cm of the strips is 0.45 cm here."""

from _o2 import page
from _o2_01 import say
from _o2_06 import ENOL_INK, HOP, PKA, panel, share

from chb.figlib import FULL, figure

H, UNIT = 2.45, 0.45
BASE = PKA["ethanol"][0]
ACIDS = (("pentane-2,4-dione", 8.95, 4, 1), ("ethyl 3-oxobutanoate", 10.68, 3, 1), ("diethyl propanedioate", 13.3, 2, 1), ("ethanal", 16.7, 1, 1),
         ("acetone", 19.3, 1, 1), ("ethyl acetate", 25.6, 2, 1), ("acetamide", 28.4, 1, 1))


@figure("o2-06-ruler-of-shares", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two paper strips, one over the other. The upper one has a line with marks from 8 to 36 and the names of seven C-H acids at their numbers, from pentane-2,4-dione at 8.95 to acetamide at 28.4. "
            "The lower one has a long arrow at 50 percent in its middle, with 76, 91, 97, 99 and 99.9 percent to the left and 24, 9, 3, 1 and 0.1 percent to the right. The arrow points to 15.9. A dashed line goes from acetone down to about 2 percent.")
def ruler(c):
    page(c, FULL, H)
    at = lambda v: 0.42 + UNIT * (v - 8)
    y, low = 2.75, 1.5
    panel(c, 0.08, y - 0.65, 13.38, 5.75, "#FBF7EC")
    c.segment((at(8), y), (at(36), y), color="ink", width=0.9)
    for v in range(8, 37):
        c.segment((at(v), y), (at(v), y - 0.14), color="ink", width=0.7)
        say(c, at(v), y - 0.38, r"\footnotesize " + str(v), "mutedtext")
    for name, v, level, side in ACIDS:
        top = y + 0.62 * level
        c.segment((at(v), y), (at(v), top), color=ENOL_INK, width=1.0)
        c.circle((at(v), y), 0.06, color=ENOL_INK, fill=ENOL_INK)
        say(c, at(v) + 0.08 * side, top, name, ENOL_INK, "right" if side == 1 else "left")
    mid = at(BASE)
    panel(c, mid - 8.1 * UNIT, 0.12, mid + 8.1 * UNIT, 2.0, "#EEF4FB")
    c.segment((mid - 8 * UNIT, low), (mid + 8 * UNIT, low), color="ink", width=0.9)
    c.path([(mid, 0.62), (mid, y - 0.56)], color=HOP, width=1.5, arrow="->")
    say(c, mid, 0.38, r"50\,\%", HOP)
    for d in (1, 2, 3, 4, 6):
        for s in (-1, 1):
            p = 100 * share(-s * d)
            c.segment((mid + s * d * UNIT, low), (mid + s * d * UNIT, low - 0.14), color="ink", width=0.7)
            say(c, mid + s * d * UNIT, low - 0.38, r"\footnotesize " + (f"{p:.1f}" if d == 6 else f"{p:.0f}"), "mutedtext")
    for s in (-1, 1):
        say(c, mid + s * 7.3 * UNIT, low - 0.38, r"\%", "mutedtext")
    c.segment((at(19.3), y - 0.56), (at(19.3), low), color=ENOL_INK, width=0.8, dash="dashed")
    say(c, mid + 8.1 * UNIT + 0.3, 1.25, "the arrow stands at", "mutedtext", "right")
    say(c, mid + 8.1 * UNIT + 0.3, 0.8, f"{BASE:.1f}, for ethoxide", "mutedtext", "right")
