"""F3, Chapter 11, fig:man-opening. One bottle of tablets, and eleven laboratories around it with their means."""

import math

from _f3_11 import IN, IODINE, OUT, bottle, house, mean, tint

from chb.figlib import FULL, figure


@figure("f3-11-opening", size=(FULL, 3.0), kind="drawing",
        alt="In the middle a bottle of tablets. Around it stand eleven small houses, each with the code of a laboratory and one number: "
            "105, 136, 124, 141, 131, 204, 103, 140, 148, 131 and 124. The house with 204 has another colour.")
def opening(c):
    names = list(IODINE)
    bottle(c, 0, -0.62, 0.95, 1.5, tint("ink", 0.72))
    c.text((0, -0.86), "30 tablets", pos="center")
    places = [(0, 1.75), (1.65, 1.6), (3.2, 1.2), (3.2, 0.0), (3.2, -1.2), (1.45, -1.35), (-1.45, -1.35), (-3.2, -1.2), (-3.2, 0.0), (-3.2, 1.2),
              (-1.65, 1.6)]
    for name, (x, y) in zip(names, places, strict=True):
        far = name == "L137"
        color = OUT if far else IN
        if x:
            side = math.copysign(1, x)
            c.segment((0.62 * side, 0.3 * y), (x - 0.62 * side, 0.82 * y), color="muted", width=0.5)
        else:
            c.segment((0, 1.0), (0, 1.18), color="muted", width=0.5)
        house(c, x, y - 0.32, 0.86, 0.72, color=color, fill=tint(color, 0.86))
        c.text((x, y - 0.11), f"{mean(IODINE[name]):.0f}", pos="center", color=color)
        c.text((x, y - 0.45), name, pos="center", size="footnotesize", color="muted")
