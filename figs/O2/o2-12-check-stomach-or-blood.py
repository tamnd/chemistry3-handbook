"""O2, Chapter 12, fig:amn-check-stomach. Three medicines, a stomach at pH 1.5 and a drop of blood at pH 7.4."""

import numpy as np
from _o2_12 import FLESH, LEMON, PAIR, _smooth, drop_of, lines, page, panel, tint, words

from chb.figlib import FULL, figure

H = 2.2


def stomach(c, x, y, s):
    p = np.array([(-0.35, 1.25), (-0.3, 0.75), (-0.05, 0.85), (0.45, 1.0), (0.85, 0.55), (0.8, -0.2), (0.35, -0.8), (-0.35, -0.9), (-0.9, -0.55), (-1.1, -0.65), (-1.12, -0.42), (-0.8, -0.2),
                  (-0.3, -0.35), (-0.15, 0.0), (-0.45, 0.5), (-0.55, 1.25)]) * s + (x, y)
    q = _smooth(p)
    c.polygon(q, color=FLESH, width=1.4, fill=tint(FLESH, 0.78))
    lake = np.array([(-0.12, -0.02), (0.82, 0.05), (0.76, -0.25), (0.35, -0.74), (-0.33, -0.83), (-0.78, -0.55), (-0.8, -0.28), (-0.3, -0.42)]) * s + (x, y)
    c.polygon(lake, color=None, fill=tint(LEMON, 0.45))


@figure("o2-12-check-stomach-or-blood", size=(FULL, H), aspect="auto", kind="story",
        alt="Three cards on the left: propranolol with the number 9.5, trimethoprim with 7.1, and a molecule of which only a nitrogen atom with a plus and four carbon neighbours is drawn. On the right a stomach "
            "with pH 1.5 and a drop of blood with pH 7.4.")
def check(c):
    page(c, FULL, H)
    for k, x in enumerate((0.1, 2.95, 5.8)):
        panel(c, x, 0.7, x + 2.65, 5.0, "ink", 0.97)
        words(c, x + 1.32, 0.35, f"{k + 1}")
        m = x + 1.32
        if k < 2:
            words(c, m, 4.45, ("propranolol", "trimethoprim")[k], PAIR)
            c.circle((m, 2.95), 0.68, color=PAIR, width=1.2, fill="white")
            words(c, m, 2.95, rf"\textbf{{{(9.5, 7.1)[k]}}}", PAIR)
            lines(c, m, 1.4, ("number of", "the partner"), "muted")
        else:
            words(c, m, 2.95, r"$\mathrm{N}$", PAIR)
            words(c, m + 0.27, 3.22, r"$+$", PAIR)
            for u in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                c.path([(m + 0.22 * u[0], 2.95 + 0.22 * u[1]), (m + 0.62 * u[0], 2.95 + 0.62 * u[1])], color="ink", width=1.1)
                words(c, m + 0.84 * u[0], 2.95 + 0.84 * u[1], r"$\mathrm{C}$")
            words(c, m, 4.45, "four neighbours", "muted")
    stomach(c, 10.1, 3.0, 1.25)
    words(c, 10.05, 1.1, "pH 1.5", LEMON)
    drop_of(c, 12.45, 2.65, 0.65, FLESH, 0.45)
    words(c, 12.45, 1.1, "pH 7.4", FLESH)
