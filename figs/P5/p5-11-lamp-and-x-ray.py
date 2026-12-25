"""P5, Chapter 11, fig:pes-lamp-and-x-ray. Two photons and how deep they reach."""

import math

from _p5 import GREY, JUMP, LOST, STRUT, electron, page, photon, says, tint
from _p5_11 import oval, panel

from chb.figlib import FULL, figure


def nitrogen(c, x, y):
    c.polygon(oval(x, y, 1.45, 0.95)[:-1], fill=tint(LOST, 0.86), color="light", width=0.8)
    for s in (-0.6, 0.6):
        c.circle((x + s, y), 0.26, color=GREY, width=1.0, fill=tint(LOST, 0.45))
        c.circle((x + s, y), 0.07, color="ink", width=0.5, fill="ink")


@figure("p5-11-lamp-and-x-ray", size=(FULL, 2.5), kind="drawing",
        alt="Two frames with the same molecule: two nuclei, each with a small dark cloud close to it, and one wide pale cloud around both. Left, a photon of 21.22 electronvolts "
            "knocks an electron out of the wide cloud. Right, a photon of 1487 electronvolts knocks one out of a small deep cloud.")
def lamp(c):
    page(c, FULL, 2.5)
    for k, (words, energy, waves, what) in enumerate((("the helium lamp", "21.22 eV", 4, ("reaches the outer electrons", "and tells about the bonds")),
                                                      ("the X-ray photon", "1487 eV", 14, ("reaches the deep electrons too", "and tells about the elements")))):
        x0 = 0.05 + 6.8 * k
        panel(c, x0, 0.05, x0 + 6.55, 5.65, words)
        x, y = x0 + 4.0, 3.2
        nitrogen(c, x, y)
        end = (x - 1.3, y) if k == 0 else (x - 0.87, y)
        photon(c, (x0 + 0.3, y), end, JUMP, waves=waves)
        c.text((x0 + 1.2, y + 0.2), STRUT + energy, pos="above", color=JUMP)
        start = (x + 0.75, y + 0.55) if k == 0 else (x - 0.5, y + 0.12)
        tip = (x + 1.75, y + 1.75) if k == 0 else (x + 0.2, y + 1.85)
        c.arrow(start, tip, color=LOST, width=1.5, dash="dash dot")
        u = math.hypot(tip[0] - start[0], tip[1] - start[1])
        electron(c, tip[0] + 0.15 * (tip[0] - start[0]) / u, tip[1] + 0.15 * (tip[1] - start[1]) / u)
        for n, t in enumerate(what):
            c.text((x0 + 3.27, 1.2 - 0.5 * n), STRUT + t)
    says(c, 13.2, 5.25, "drawn")
