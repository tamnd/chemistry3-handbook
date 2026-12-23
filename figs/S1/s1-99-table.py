"""S1, Back matter, fig:s1-table. What the nine materials of the book do: a full dot is yes, a half dot is some do, a ring is no."""

import numpy as np
from _s1 import CM, INK, STRUT, WORD, Art, box, oval, page, thing

from chb.figlib import FULL, figure

COLOURS = "real"
HEAD = (("hard", 4.35), ("bends", 5.75), ("stretches", 7.35), ("waterproof", 9.2), ("see-through", 11.05), ("magnet", 12.65))
ROWS = (("wood", "#+oooo"), ("metal", "#+o#o+"), ("plastic", "+++#+o"), ("glass", "#oo##o"), ("pottery", "#oo#oo"), ("paper", "o#oo+o"), ("cloth", "o#+o+o"), ("rubber", "o###oo"), ("stone", "#oo+oo"))


@figure("s1-99-table", size=(FULL, 3.5), kind="graph",
        alt="A table with nine materials and six words: hard, bends, stretches, waterproof, see-through, magnet. "
            "Wood: hard yes, bends some, the others no. Metal: hard and waterproof yes, bends and magnet some, the others no. "
            "Plastic: waterproof yes, magnet no, the others some. Glass: hard, waterproof and see-through yes, the others no. Pottery: hard and waterproof yes, the others no. "
            "Paper: bends yes, see-through some, the others no. Cloth: bends yes, stretches and see-through some, the others no. "
            "Rubber: bends, stretches and waterproof yes, the others no. Stone: hard yes, waterproof some, the others no.")
def the_table(c):
    page(c, FULL, 3.5)
    a, top, h = Art(c), CM * 3.5, 0.875
    for w, x in HEAD:
        c.text((x, top - 0.42), STRUT + w, size="normalsize", color=INK)
    for k, (m, row) in enumerate(ROWS):
        y = top - 0.85 - h * (k + 1)
        if k % 2 == 0:
            a.shape(box(0.05, y, 13.4, y + h, 0.08), "#F6F1E6", None)
        thing(Art(c, (0.65, y + 0.12), 0.42), "swatch", m)
        c.text((1.3, y + h / 2), STRUT + m, pos="right", size=WORD, color=INK)
        for (_, x), v in zip(HEAD, row, strict=True):
            p = (x, y + h / 2)
            a.shape(oval(p, 0.24, 0.24, n=48), INK if v == "#" else "#FFFFFF", INK, 1.8)
            if v == "+":
                a.shape(np.array([(p[0] + 0.24 * np.cos(t), p[1] + 0.24 * np.sin(t)) for t in np.linspace(np.pi / 2, 3 * np.pi / 2, 24)]), INK, INK, 0.8)
