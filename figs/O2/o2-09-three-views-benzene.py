"""O2, Chapter 9, fig:bnz-three-views. Benzene and bromine in the dark: the colour, the molecules, the drawing."""

import math

from _o2_09 import OUT, page, panel, sticks, tube, words

from chb.figlib import FULL, figure, tint

H = 2.35


@figure("o2-09-three-views-benzene", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three fields. Left, what you notice: a closed tube in the dark with an orange liquid, and the words the colour stays. Middle, what the molecules do: flat rings and pairs "
            "of bromine atoms between them, and nothing is joined. Right, what a chemist writes: the ring with three double bonds, Br2 and a question mark.")
def three(c):
    page(c, FULL, H)
    xs = (0.05, 4.55, 9.05)
    for x, t in zip(xs, ("what you notice", "what the molecules do", "what a chemist writes"), strict=True):
        panel(c, x, 0.05, x + 4.35, 5.2)
        words(c, x + 2.18, 5.55, t)
    c.rounded_rect(0.35, 1.15, 4.1, 4.95, 0.1, fill=tint("ink", 0.45), color=None, layer=0)
    tube(c, 2.2, 1.45, 1.0, 2.85, "#EA580C", 0.62, 0.35)
    words(c, 2.2, 0.6, "the colour stays", OUT)
    for x, y, a in ((5.5, 4.2, 0), (7.95, 3.95, 20), (6.65, 2.75, 45), (5.35, 1.5, 10), (8.0, 1.6, 35)):
        sticks(c, x, y, 6, (0, 2, 4), bondlength=0.5, start=90 + a)
    for x, y, a in ((6.75, 4.35, 25), (5.3, 2.85, 80), (8.1, 2.8, 120), (6.7, 1.4, 160)):
        u = (0.19 * math.cos(math.radians(a)), 0.19 * math.sin(math.radians(a)))
        for s in (1, -1):
            c.circle((x + s * u[0], y + s * u[1]), 0.21, n=40, fill="#C2673A", color="#7C2D12", width=0.7)
    words(c, 6.72, 0.55, "ring and bromine pass by")
    sticks(c, 11.22, 3.55, 6, (0, 2, 4), bondlength=0.95)
    words(c, 11.22, 1.75, r"$\mathrm{C_6H_6\;+\;Br_2\;\longrightarrow\;?}$")
    words(c, 11.22, 0.7, "three double bonds", "muted")
