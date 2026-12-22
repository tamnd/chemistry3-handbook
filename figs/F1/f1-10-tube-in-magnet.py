"""F1, Chapter 10, fig:wav-tube-in-magnet. The tube in the magnet, the small magnets that turn, and the signal."""

import math
import random

from _f1_10 import FIRST, HEAVY, SECOND, SUM

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch


@figure("f1-10-tube-in-magnet", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three panels. What you see: a thin tube with a coil around it, between two poles of a magnet. What the nuclei do: a row of eight circles with "
            "arrows that all point the same way, and a row below with arrows in all directions. What the symbols say: the signal is s zero times a falling "
            "exponential times a turning arrow.")
def tube_in_magnet(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    for y0, y1, word in ((7.6, 9.2, "magnet"), (0.9, 2.5, "")):
        see.rounded_rect(1.2, y0, 8.8, y1, 0.3, fill=tint(FIRST, 0.75), color=FIRST, width=1.0)
        if word:
            see.text((5, 8.4), word, pos="center", gap=0, color=FIRST)
    see.path([(4.45, 7.3), (4.45, 3.3), (4.7, 2.85), (5.0, 2.7), (5.3, 2.85), (5.55, 3.3), (5.55, 7.3)], width=1.2)
    see.polygon([(4.5, 6.4), (4.5, 3.32), (4.73, 2.92), (5.0, 2.78), (5.27, 2.92), (5.5, 3.32), (5.5, 6.4)], fill=tint(SUM, 0.7), color="none", width=0)
    for k in range(4):
        y = 4.1 + 0.55 * k
        see.path([(4.3, y), (5.0, y - 0.2), (5.7, y + 0.1)], color=SECOND, width=1.6)
    see.path([(5.7, 5.85), (7.2, 5.85)], color=SECOND, width=1.0)
    see.path([(4.3, 4.1), (4.3, 3.7), (7.2, 3.7)], color=SECOND, width=1.0)
    see.text((7.3, 4.8), "coil", pos="right", gap=0, color=SECOND)
    see.text((4.2, 5.0), "tube", pos="left", gap=3)
    rng = random.Random(5)
    for y, words, spread in ((6.35, "after the pulse", 0.0), (1.45, "seconds later", 1.0)):
        do.text((5, y + 2.45), words, pos="center", gap=0)
        for k in range(8):
            o = (1.5 + 2.3 * (k % 4), y + 0.85 - 1.45 * (k // 4) + 0.1)
            a = 0.9 + spread * (k * math.pi / 4 + rng.uniform(-0.25, 0.25))
            dx, dy = 0.54 * math.cos(a), 0.54 * math.sin(a)
            do.circle(o, 0.62, fill=tint(FIRST, 0.85), color="muted", width=0.6)
            do.arrow((o[0] - dx, o[1] - dy), (o[0] + dx, o[1] + dy), color=FIRST, width=HEAVY - 0.3)
    symbols.label((5, 7.4), r"s(t) = s_0\,\mathrm{e}^{-t/\tau}\,\mathrm{e}^{\mathrm{i}2\pi\nu_0 t}", pos="center")
    symbols.label((5, 5.2), r"s_0", pos="center", color=SUM)
    symbols.text((5, 4.1), "all together", pos="center", gap=0)
    symbols.label((5, 2.6), r"\mathrm{e}^{-t/\tau}", pos="center", color=SUM)
    symbols.text((5, 1.4), "they lose step", pos="center", gap=0)
