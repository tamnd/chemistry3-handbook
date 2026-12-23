"""S14, Chapter 3, fig:brg-lab-film. Lamp, strip, film and eye from above, with the places of the red pictures."""

import math

from _s14_03 import RED, STRUT, eye, film, lamp, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

K = 0.048                                          # cm of the page for 1 cm in the room
SIDE = 100 * math.tan(math.radians(film(2000)))
assert abs(SIDE - 33.2) < 0.05


@figure("s14-03-lab-light-through-a-film", size=(FULL, 2.95), kind="apparatus",
        alt="From above. A wall at the top with a strip of paper, 2 metres long. A red lamp stands in the middle of the strip, and two pale red pictures stand to its left and right. The film stands 100 centimetres in front of the wall, and an eye behind the film looks at the lamp. Dashed lines go from the film to the two pictures. A helper stands at the wall with a pencil.")
def lab_film(c):
    page(c, FULL, 2.95)
    x, wall, near = 5.6, 6.5, 6.5 - 100 * K
    c.path([(0.4, wall), (13.0, wall), (13.0, wall + 0.35), (0.4, wall + 0.35)], closed=True, color="ink", width=0.8, fill="light")
    c.path([(x - 100 * K, wall - 0.12), (x + 100 * K, wall - 0.12), (x + 100 * K, wall), (x - 100 * K, wall)], closed=True, color="ink", width=0.7, fill="#FFFDF5")
    for s in (1, -1):
        c.segment((x, near), (x + s * SIDE * K, wall - 0.3), color=tint(RED, 0.4), width=1.1, dash="dashed")
        c.circle((x + s * SIDE * K, wall - 0.3), 0.11, color=RED, width=0.8, fill=tint(RED, 0.7))
    c.segment((x, near), (x, wall - 0.3), color=RED, width=1.5)
    lamp(c, x, wall - 0.3, 0.13)
    c.segment((x - 0.7, near), (x + 0.7, near), color="ink", width=2.4)
    for i in range(15):
        c.segment((x - 0.63 + 0.09 * i, near - 0.1), (x - 0.63 + 0.09 * i, near + 0.1), color="ink", width=0.5)
    eye(c, x, near - 0.65, 90)
    ph.dimension(c, (x - 3.4, near), (x - 3.4, wall), r"100\ \mathrm{cm}", 0.0)
    c.segment((x - 3.55, near), (x - 0.9, near), color="muted", width=0.5, dash="dashed")
    p = x + SIDE * K
    c.circle((p + 0.85, wall - 0.75), 0.24, color="ink", width=1.2, fill="white")
    c.path([(p + 0.45, wall - 0.95), (p + 0.85, wall - 1.02), (p + 1.25, wall - 0.95)], color="ink", width=1.6)
    c.segment((p + 0.45, wall - 0.95), (p + 0.12, wall - 0.5), color="ink", width=1.4)
    c.segment((p + 0.18, wall - 0.58), (p + 0.03, wall - 0.14), color="#B45309", width=2.0)
    c.text((p + 1.45, wall - 0.75), STRUT + "a helper with a pencil", pos="right", gap=0)
    c.text((x + 0.95, near), STRUT + "film", pos="right", gap=0)
    c.text((x + 0.95, near - 0.65), STRUT + "your eye", pos="right", gap=0)
    c.text((x, 7.12), STRUT + "wall with a strip of paper")
    for q, to, words in (((x + 0.12, wall - 0.5), (x + 3.0, 4.3), "the red LED"), ((x + SIDE * K + 0.02, wall - 0.42), (x + 3.0, 4.85), "a red picture")):
        c.segment(q, to, color="muted", width=0.6)
        c.text((to[0] + 0.08, to[1]), STRUT + words, pos="right", gap=0)
