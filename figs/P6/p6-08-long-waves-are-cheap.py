"""P6, Chapter 8, fig:qui-long-waves. One step for all atoms, and the ladders of six tones, at a low temperature."""

from _p6_08 import BACK, FACTOR, FULL, GREY, MANY, SMALL, WAY, hatch, page, rungs, words

from chb.figlib import figure

STEPS = (0.22, 0.45, 0.8, 1.3, 1.9, 2.6)  # in units of kT


@figure("p6-08-long-waves-are-cheap", size=(FULL, 2.9), kind="energy-profile",
        alt="Left: a ladder whose first step is twice as high as kT. Right: six ladders side by side, from steps of a fifth of kT up to more "
        "than two and a half kT. Three of them have a level below kT above the lowest one.")
def f(c):
    page(c, FULL, 2.9)
    y0, k, top = 1.45, 1.35, 3.7
    hatch(c, 0.6, y0, 12.9, y0 + k, color=GREY, step=0.34, width=0.35)
    c.segment((0.6, y0 + k), (12.9, y0 + k), color=GREY, width=1.0, dash="dashed", layer=BACK)
    words(c, 0.65, y0 + k + 0.3, "$kT$", pos="right", color=GREY)
    rungs(c, 1.7, 3.6, y0, k, [2.0 * n for n in range(2)], color=FACTOR, width=2.0)
    words(c, 2.65, 6.75, "one step for all", color=FACTOR)
    words(c, 2.65, 1.0, "all asleep", color=FACTOR)
    c.segment((4.5, 0.4), (4.5, 7.0), color=GREY, width=0.6)
    for i, s in enumerate(STEPS):
        x = 4.95 + 1.33 * i
        color = WAY if s < 1 else MANY
        rungs(c, x, x + 1.05, y0, k, [s * n for n in range(int(top / s) + 1)], color=color, width=1.3 if s < 0.3 else 1.8)
    assert sum(s < 1 for s in STEPS) == 3
    words(c, 8.8, 6.75, "six of the tones, from slow to fast", color="ink")
    words(c, 6.8, 1.0, "awake", color=WAY)
    words(c, 10.8, 1.0, "asleep", color=MANY)
    words(c, 8.8, 0.4, "long waves \\hspace{3.4cm} short waves", size=SMALL, color=GREY)
