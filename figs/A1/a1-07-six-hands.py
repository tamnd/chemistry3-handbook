"""A1, Chapter 7, fig:edt-six-hands. Four metal ions with partners that have one hand each, and four with a claw."""

import math

from _a1_07 import CLAW, EDGE, STRUT, box, claw, metal, page

from chb.figlib import FULL, figure

LEFT = ((1.55, 3.95, 0), (4.6, 4.05, 2), (1.6, 1.55, 4), (4.65, 1.6, 1))
WATERS = ((7.45, 5.15), (8.4, 4.6), (9.4, 5.1), (7.6, 3.9), (9.2, 3.75), (10.0, 4.2), (13.0, 5.2), (12.95, 2.6), (11.9, 2.1), (10.65, 1.35), (12.0, 0.8), (13.0, 1.3))


def water(c, x, y, r=0.17):
    c.circle((x, y), r, n=24, fill="#E6EEF5", color="#7C93A8", width=0.9)


@figure("a1-07-six-hands", size=(FULL, 2.95), aspect="auto", kind="particles",
        alt="Left, four metal ions, each with six neighbours. They hold no, one, two and four amber partners, and waters in the other places. Right, two metal ions, and each "
            "has one claw round it that holds it with two nitrogens and four oxygens. Twelve waters swim free.")
def hands(c):
    page(c, FULL, 2.95)
    box(c, 0.08, 0.25, 6.2, 5.6, "partners with one hand")
    box(c, 7.0, 0.25, 13.38, 5.6, "one partner with six hands")
    assert sum(6 - n for *_, n in LEFT) == 17 and len(WATERS) == 2 * 6
    for x, y, n in LEFT:
        for k in range(6):
            t = math.radians(90 + 60 * ((k * 2) % 6 + (k * 2) // 6))
            p = (x + 0.88 * math.cos(t), y + 0.88 * math.sin(t))
            c.segment((x + 0.42 * math.cos(t), y + 0.42 * math.sin(t)), p, color=EDGE, width=1.0)
            if k < n:
                c.circle(p, 0.24, n=30, fill=CLAW, color=CLAW, width=0.8)
            else:
                water(c, *p, 0.22)
        metal(c, x, y, "Ca", 0.42, "\\mathrm{M}")
    for x, y in ((8.75, 1.75), (11.6, 4.1)):
        claw(c, x, y, 1.28, "\\mathrm{M}")
    for q in WATERS:
        water(c, *q, 0.22)
    c.text((6.6, 2.95), "or", color="mutedtext")
