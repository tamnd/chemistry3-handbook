"""O2, Chapter 6, fig:alp-powers. Seven C-H acids on one ladder. interactive/forty-powers moves the line."""

from _o2 import CENTRE, page, tint
from _o2_01 import say
from _o2_06 import METHANE, PKA, RT10, axis

from chb.figlib import FULL, figure

H = 2.6
ROWS = ((PKA["pentane-2,4-dione"][0], ("pentane-", "2,4-dione"), 1), (PKA["ethyl 3-oxobutanoate"][0], ("ethyl 3-oxo-", "butanoate"), -1), (PKA["ethanal"][0], ("ethanal",), 1),
        (PKA["acetone"][0], ("acetone",), -1), (PKA["ethyl acetate"][0], ("ethyl acetate",), 1), (PKA["acetamide C-H"][0], ("acetamide",), -1), (METHANE, ("methane",), 1))
HERE = PKA["acetone"][0]


@figure("o2-06-forty-powers", size=(FULL, H), aspect="auto", kind="graph",
        alt="A scale of acid numbers from 5 to 60 with seven C-H acids: pentane-2,4-dione 8.95, ethyl 3-oxobutanoate 10.68, ethanal 16.7, acetone 19.3, ethyl acetate 25.6, acetamide 28.4 and, far to the right, methane 56. "
            "A bar from acetone to methane is 36.7 powers of ten, or 210 kilojoules per mole.")
def powers(c):
    page(c, FULL, H)
    at = lambda v: 0.55 + (v - 5) * 0.2265
    y = 3.05
    c.rounded_rect(at(HERE), y - 0.17, at(METHANE), y + 0.17, 0.02, color=None, fill=tint(CENTRE, 0.8))
    c.segment((at(5) - 0.2, y), (at(60) + 0.2, y), color="ink", width=1.0)
    axis(c, at(5) - 0.2, at(60) + 0.2, 1.0, range(5, 61, 5), at)
    say(c, at(32.5), 0.22, "acid number: each step is a factor of ten", "mutedtext")
    for v, words, side in ROWS:
        mine = v == HERE
        c.circle((at(v), y), 0.11, color="ink", width=0.7, fill=CENTRE)
        c.segment((at(v), y + 0.14 * side), (at(v), y + 0.62 * side), color="muted", width=0.6)
        lines = (*words, f"{v:g}")
        for k, w in enumerate(lines):
            h = y + side * 0.85 + 0.4 * ((len(lines) - 1 - k) if side == 1 else -k)
            say(c, at(v), h, w, "mutedtext" if k == len(lines) - 1 else "ink")
    c.segment((at(HERE), 1.0), (at(HERE), 1.45), color=CENTRE, width=1.2)
    c.segment((at(HERE), y), (at(HERE), 5.3), color=CENTRE, width=1.2)
    mid = at((HERE + METHANE) / 2) + 1.0
    n = METHANE - HERE
    c.path([(at(HERE), 5.3), (at(METHANE), 5.3)], color=CENTRE, width=1.2, arrow="<->")
    say(c, mid, 5.65, f"{n:.1f} powers of ten, about {round(n * RT10, -1):.0f} kJ/mol", CENTRE)
