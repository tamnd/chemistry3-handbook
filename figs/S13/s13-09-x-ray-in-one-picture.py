"""S13, Chapter 9, fig:mos-x-ray-in-one-picture. How a copper atom makes an X-ray, in three steps. Only the inner shells."""

import math

from _s13 import electron
from _s13_09 import BLUE, PROTONS_OF, RED

from chb.figlib import FULL, figure, tint

STEPS = (("a fast electron", "hits an inner one"), ("the first shell", "has a gap"), ("one drops in,", "a packet leaves"))
R1, R2 = 1.35, 2.75


@figure("s13-09-x-ray-in-one-picture", size=(FULL, 2.7), panels=3, cols=3, kind="story",
        alt="Three pictures of an atom with a nucleus of 29 plus charges, two electrons on the first ring and eight on the second. First: a fast electron from outside knocks one electron of the first ring out. "
            "Second: the first ring has one electron and a gap. Third: an electron of the second ring drops into the gap, and an X-ray leaves the atom.")
def story(cs):

    for k, c in enumerate(cs):
        c.view(-4.2, 4.2, -4.6, 3.7)
        c.text((0, -3.65), STEPS[k][0], gap=0)
        c.text((0, -4.35), STEPS[k][1], gap=0)
        c.circle((0, 0), 0.62, fill=RED, color=RED, width=0.5)
        c.label((0, 0), rf"+{PROTONS_OF}", pos="center", color="white", size="footnotesize", tick=True)
        for q in (R1, R2):
            c.circle((0, 0), q, color="muted", width=0.6, dash="dashed")
        electron(c, 0, -R1, 0.25)
        gone = 1 if k == 2 else None
        for i in range(8):
            a = math.radians(22.5 + 45 * i)
            if i != gone:
                electron(c, R2 * math.cos(a), R2 * math.sin(a), 0.25)
        a = math.radians(22.5 + 45)
        if k == 0:
            electron(c, 0, R1, 0.25)
            c.arrow((-4.1, 2.35), (-0.35, 1.45), color=BLUE, width=1.6)
            electron(c, -4.0, 2.33, 0.25)
            c.arrow((0.3, 1.45), (3.9, 2.2), color=BLUE, width=1.2, dash="dashed")
        if k == 1:
            c.circle((0, R1), 0.27, color=RED, width=1.0, fill="white")
        if k == 2:
            electron(c, 0, R1, 0.25)
            c.circle((R2 * math.cos(a), R2 * math.sin(a)), 0.27, color=RED, width=1.0, fill="white")
            c.arrow((0.88 * R2 * math.cos(a), 0.88 * R2 * math.sin(a)), (0.22, R1 + 0.22), color=BLUE, width=1.4)
            n = 60
            wave = [(-0.4 - 3.4 * i / n, 1.5 + 1.4 * i / n + 0.2 * math.sin(2 * math.pi * 7 * i / n)) for i in range(n + 1)]
            c.path(wave, color=RED, width=1.3)
            c.arrow(wave[-1], (-4.15, 3.05), color=RED, width=1.3)
