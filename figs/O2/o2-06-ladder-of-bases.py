"""O2, Chapter 6, fig:alp-bases. The C-H acids on the left and the bases on the right, each at an acid number."""

from _o2 import CENTRE, page
from _o2_01 import say
from _o2_06 import PKA

from chb.figlib import FULL, figure

H = 3.1
ACIDS = ("pentane-2,4-dione", "ethyl 3-oxobutanoate", "diethyl propanedioate", "ethanal", "acetone", "ethyl acetate", "acetamide C-H")
BASES = (("phenoxide", PKA["phenol"][0]), ("hydroxide in water", PKA["water"][0]), ("ethoxide", PKA["ethanol"][0]), ("the amide base", PKA["di(propan-2-yl)amine N-H"][0]))


@figure("o2-06-ladder-of-bases", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two upright lines with numbers from 8 to 37. Left, C-H acids: pentane-2,4-dione 8.95, ethyl 3-oxobutanoate 10.68, diethyl propanedioate 13.3, ethanal 16.7, acetone 19.3, ethyl acetate 25.6, acetamide 28.4. "
            "Right, bases at the number of their acid: phenoxide 9.99, hydroxide in water 14, ethoxide 15.9, the amide base 36. From ethoxide a full line goes down to ethyl 3-oxobutanoate, and a dashed line goes up to acetone.")
def ladder(c):
    page(c, FULL, H)
    at = lambda v: 0.55 + (v - 8) * 0.217
    left, right = 5.0, 9.0
    for x in (left, right):
        c.segment((x, at(8)), (x, at(37)), color="ink", width=1.0)
    for name in ACIDS:
        v = PKA[name][0]
        c.circle((left, at(v)), 0.1, color="ink", width=0.7, fill=CENTRE)
        say(c, left - 0.3, at(v), f"{name.removesuffix(' C-H')} \\ {v:g}", pos="left")
    for name, v in BASES:
        c.circle((right, at(v)), 0.1, color="ink", width=0.7, fill="#1D4ED8")
        say(c, right + 0.3, at(v), f"{v:g}{chr(46) + "0" if v == 14 else ""} \\ {name}", pos="right")
    base = at(PKA["ethanol"][0])
    down, up = at(PKA["ethyl 3-oxobutanoate"][0]), at(PKA["acetone"][0])
    c.path([(right - 0.18, base - 0.05), (left + 0.2, down + 0.05)], color=CENTRE, width=1.3, arrow="->")
    c.path([(right - 0.18, base + 0.04), (left + 0.2, up - 0.04)], color="muted", width=1.0, arrow="->", dash="dashed")
    say(c, 7.0, 0.62, "down: most reacts", CENTRE)
    say(c, 7.0, at(20.6), "up: a trace", "mutedtext")
    say(c, left - 0.3, 7.45, r"\textbf{C−H acids}", pos="left")
    say(c, right + 0.3, 7.45, r"\textbf{bases}", pos="right")
