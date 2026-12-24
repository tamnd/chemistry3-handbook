"""O2, Chapter 10, fig:dir-slider, the still picture: the settings for toluene. The moving picture is interactive/factor-slider."""

import math

from _o2 import page
from _o2_10 import CENTRE, GREY, IN, OUT, say, tint

from chb.figlib import FULL, figure

H = 2.5
SPEED, ORTHO, META = 150, 48, 2                                         # the settings; para is the rest


@figure("o2-10-factor-slider", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left, three sliders: speed 150, ortho 48 %, meta 2 %, and the rest of 50 % for para. Right, three bars on a scale in powers of ten with a thick line at 1: ortho 216, meta 9, para 450.")
def slider(c):
    page(c, FULL, H)
    for y, words, part in ((5.4, f"speed: {SPEED}", (math.log10(SPEED) + 3) / 8), (3.9, rf"\textit{{ortho}}: {ORTHO}\,\%", ORTHO / 100), (2.4, rf"\textit{{meta}}: {META}\,\%", META / 100)):
        say(c, 0.4, y + 0.45, words, pos="right")
        c.segment((0.4, y), (5.4, y), color=GREY, width=2.4)
        c.circle((0.4 + 5.0 * part, y), 0.17, color=CENTRE, width=1.2, fill="white")
    say(c, 0.4, 1.3, rf"\textit{{para}}: the rest, {100 - ORTHO - META}\,\%", pos="right")
    f = [6 * SPEED * x / 100 / n for x, n in ((ORTHO, 2), (META, 2), (100 - ORTHO - META, 1))]
    at = lambda v: 1.9 + 0.62 * math.log10(v)
    for n in range(-1, 6):
        c.segment((7.4, at(10.0 ** n)), (13.2, at(10.0 ** n)), color="light", width=0.6)
        c.label((7.25, at(10.0 ** n)), {0: "1", 1: "10", -1: "0.1"}.get(n, f"10^{n}"), pos="left", gap=0)
    for k, (v, colour, name) in enumerate(zip(f, (IN, OUT, CENTRE), ("ortho", "meta", "para"), strict=True)):
        x = 7.9 + 1.8 * k
        c.polygon([(x, at(1)), (x + 1.1, at(1)), (x + 1.1, at(v)), (x, at(v))], color=colour, width=0.9, fill=tint(colour, 0.4))
        say(c, x + 0.55, at(v) + 0.27, f"{v:.0f}")
        say(c, x + 0.55, 0.7, r"\textit{" + name + "}")
    c.segment((7.4, at(1)), (13.2, at(1)), color="ink", width=2.0)
    say(c, 7.4, 5.75, "factor of one place", pos="right")
