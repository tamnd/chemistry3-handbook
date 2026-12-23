"""Q1, Chapter 1, fig:col-no-hand. A string at three lengths and its tone, which goes as one over the length."""

import math

from _q1 import GREY, KINETIC, PLUS, STRUT, page, tint

from chb.figlib import FULL, figure

LENGTHS = ((1.0, "whole", "tone 1"), (2 / 3, "two thirds", "tone 1.5"), (1 / 2, "half", "tone 2"))


@figure("q1-01-no-hand-that-pushes", size=(FULL, 2.2), kind="drawing", aspect="auto",
        alt="Three strings between two fixed ends, each with half a wave. The second is held at two thirds and the third at a half of "
            "the length. The tones are 1, 1.5 and 2 times the first. Next to each one a bar gives the energy of an electron in a room "
            "of the same proportion: 1, 2.25 and 4.")
def no_hand(c):
    page(c, FULL, 2.2)
    full = 6.0
    c.text((2.0 + full / 2, 5.2), STRUT + "a string", pos="center")
    c.text((9.0, 5.2), STRUT + "its tone", pos="center")
    c.text((11.7, 5.2), STRUT + "electron: energy", pos="center")
    for k, (part, word, tone) in enumerate(LENGTHS):
        y = 4.2 - 1.55 * k
        c.text((0.1, y), STRUT + word, pos="right", gap=0)
        c.segment((2.0, y), (2.0 + full, y), color=tint(GREY, 0.5), width=0.8)
        for s in (1, -1):
            c.path([(2.0 + full * part * i / 60, y + s * 0.42 * math.sin(math.pi * i / 60)) for i in range(61)], color=PLUS,
                   width=1.6 if s > 0 else 0.8, dash="solid" if s > 0 else "dashed")
        for x in (2.0, 2.0 + full):
            c.circle((x, y), 0.09, color=None, fill="ink")
        if part < 1:
            c.polygon([(2.0 + full * part - 0.07, y - 0.35), (2.0 + full * part + 0.07, y - 0.35), (2.0 + full * part + 0.07, y + 0.35),
                       (2.0 + full * part - 0.07, y + 0.35)], fill="#B45309", color=None)
        c.text((9.0, y), STRUT + tone, pos="center")
        e = 1 / part ** 2
        c.polygon([(10.4, y - 0.17), (10.4 + 0.5 * e, y - 0.17), (10.4 + 0.5 * e, y + 0.17), (10.4, y + 0.17)], fill=KINETIC, color=None)
        c.text((10.4 + 0.5 * e, y), f"{e:.2f}".rstrip("0").rstrip("."), pos="right", gap=5)
