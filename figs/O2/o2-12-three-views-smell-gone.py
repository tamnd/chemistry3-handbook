"""O2, Chapter 12, fig:amn-three-views. The drop of lemon juice as you smell it, as a molecule and as an equation."""

import numpy as np
from _o2_12 import FILL, LEMON, PAIR, PROTON, WATER, bent, charge, dots, drop_of, fish, lines, page, panel, plate, tint, words

from chb.figlib import FULL, figure

H = 2.5


def amine(c, x, y, s=0.62):
    """Trimethylamine with the letters, seen as a plane drawing. The pair points up."""
    for a in (180, 270, 0):
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        c.path([(x, y) + 0.2 * u, (x, y) + s * u], color="ink", width=1.1)
        w = 0.35 if a != 270 else 0.24
        words(c, *((x, y) + (s + w) * u), r"$\mathrm{H_3C}$" if a == 180 else r"$\mathrm{CH_3}$")
    words(c, x, y, r"$\mathrm{N}$", PAIR)


@figure("o2-12-three-views-smell-gone", size=(FULL, H), aspect="auto", kind="story",
        alt="Three panels. First, a fish on a plate with drops of lemon juice, and three waves of smell above it that get thinner. Second, trimethylamine with its lone pair takes a proton from an oxonium "
            "ion, and below it the ion with four neighbours and a plus sign lies in water. Third, the same step as an equation.")
def views(c):
    page(c, FULL, H)
    w = 4.3
    for k, t in enumerate(("what you notice", "what the molecules do", "what we write")):
        panel(c, 0.1 + 4.48 * k, 0.75, 0.1 + 4.48 * k + w, 6.25, "muted", 0.95)
        words(c, 0.1 + 4.48 * k + w / 2, 0.36, t)
    plate(c, 2.2, 1.6, 1.85, 0.4)
    fish(c, 2.1, 1.75, 0.95)
    t = np.linspace(0, 1, 40)
    for k, (width, dash) in enumerate(((2.2, "solid"), (1.3, "solid"), (0.8, "dashed"))):
        x = 1.05 + 1.05 * k
        c.path(np.stack([x + 0.13 * np.sin(9 * t), 2.7 + 2.5 * t], axis=1), color=PAIR, width=width, dash=dash)
    for x, y in ((1.55, 2.4), (2.6, 2.6)):
        drop_of(c, x, y, 0.12, LEMON, 0.55)
    x = 6.35
    amine(c, x, 4.35)
    dots(c, (x, 4.35), (x, 3.0), 0.3)
    words(c, x - 0.02, 5.65, r"$\mathrm{H}$", PROTON)
    c.path([(x + 0.2, 5.65), (x + 0.6, 5.65)], color="ink", width=1.1)
    words(c, x + 1.02, 5.67, r"$\mathrm{OH_2^+}$")
    bent(c, (x - 0.12, 4.75), (x - 0.18, 5.45), 0.22)
    bent(c, (x + 0.42, 5.77), (x + 0.8, 5.93), 0.13)
    c.rounded_rect(4.72, 0.9, 8.74, 2.95, 0.12, color=None, fill=tint(WATER, 0.85), layer=FILL)
    amine(c, x, 1.86, 0.5)
    c.path([(x, 2.06), (x, 2.4)], color="ink", width=1.1)
    words(c, x, 2.62, r"$\mathrm{H}$", PROTON)
    charge(c, x + 0.33, 2.14, "+", PROTON, 0.14)
    words(c, 8.18, 2.6, "water", WATER)
    x = 11.2
    lines(c, x, 4.2, (r"$\mathrm{N(CH_3)_3 + H_3O^+}$", r"$\longrightarrow\ \mathrm{HN(CH_3)_3^+ + H_2O}$"), leading=0.75)
    words(c, x, 2.55, "nothing is lost:", "muted")
    words(c, x, 2.1, "3 C, 1 N, 12 H, 1 O", "muted")
