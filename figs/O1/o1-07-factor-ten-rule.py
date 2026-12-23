"""O1, Chapter 7, fig:hil-factor-ten-rule. Four stairs of 5.7 kJ/mol; on each one a tenth of the tries is left."""

import math

from _o1_07 import HILL, R, page, tint

from chb.figlib import FULL, figure

STAIR = 5.7
for _n in range(1, 4):
    assert abs(math.exp(-STAIR * _n / (R * 298.15)) * 10 ** _n - 1) < 0.02


@figure("o1-07-factor-ten-rule", size=(FULL, 2.3), kind="drawing",
        alt="Four stairs. On the ground stand a thousand dots. On the first stair, 5.7 kilojoule per mole up, a hundred are left, on the second, "
            "11.4 up, ten, and on the third, 17.1 up, one.")
def stairs(c):
    page(c, FULL, 2.3)
    w, h, x0 = 3.1, 0.62, 0.45
    for k in range(4):
        x, top = x0 + k * w, 0.75 + k * h
        c.path([(x, 0.3), (x + w, 0.3), (x + w, top), (x, top)], closed=True, color=HILL, width=0.8, fill=tint(HILL, 0.86 - 0.08 * k))
        c.label((x + w / 2, top - 0.27), f"+{5.7 * k:.1f}\\,\\mathrm{{kJ/mol}}" if k else r"0", pos="center", size="footnotesize", tick=True)
        many = 1000 // 10 ** k
        wide = {1000: 50, 100: 20, 10: 10, 1: 1}[many]
        gap = {1000: 0.055, 100: 0.1, 10: 0.17, 1: 0.2}[many]
        r = {1000: 0.02, 100: 0.036, 10: 0.06, 1: 0.09}[many]
        left = x + w / 2 - (wide - 1) * gap / 2
        for i in range(many):
            c.circle((left + (i % wide) * gap, top + 0.14 + (i // wide) * gap), r, color=HILL, width=0.2, fill=HILL)
        rows = many // wide
        c.text((x + w / 2, top + 0.2 + rows * gap), f"{many:,}".replace(",", " ") if many < 1000 else "1000", pos="above", gap=2)
    c.text((x0, 5.35), "how many of 1000 tries are still enough", pos="right", gap=0, color="mutedtext")
