"""F2, Chapter 4, fig:wei-eye. One surface in a cylinder of 100 mL and three eyes: above, level and below."""

import math

from _f2_04 import PUSH, WATER
from _f2_04_glass import area, eye, tube

from chb.figlib import FULL, figure

R, ML, V = 14.0, 1000 / area(28.0), 100.0
UP = R * math.tan(math.radians(20))                                        # the line meets the front wall above the water
DOWN = R * math.tan(math.asin(math.sin(math.radians(20)) / 1.33))          # below, the light bends as it leaves the water
READ = [V + UP / ML, V, V - DOWN / ML]
assert abs(UP - 5.10) < 0.01 and abs(READ[0] - 103.1) < 0.05 and abs(READ[2] - 97.7) < 0.05


@figure("f2-04-eye-and-meniscus", size=(FULL, 3.1), kind="apparatus",
        alt="A piece of a measuring cylinder with the lowest point of the water at 100 millilitres, and three eyes on the left. The line from the "
            "eye above crosses the front wall at 103.1, the level line at 100, and the line from the eye below at 97.7 millilitres.")
def eye_and_meniscus(c):
    def y(v):
        return (v - V) * ML
    tube(c, 0, R, y(89), y(110.4), level=0, rise=3.2)
    for v in range(90, 111):
        n = 6 if v % 10 == 0 else (4.4 if v % 5 == 0 else 2.6)
        c.segment((-R, y(v)), (-R + n, y(v)), width=0.7)
        if v % 10 == 0:
            c.text((R, y(v)), f"{v} mL", pos="right", gap=4)
    far = 34.0
    a, b = math.tan(math.radians(20)), math.tan(math.radians(20))
    lines = [((-R - far, UP + far * a), UP, -20, PUSH), ((-R - far, 0), 0.0, 0, WATER), ((-R - far, -DOWN - far * b), -DOWN, 20, PUSH)]
    for (x, z), wall, angle, colour in lines:
        c.path([(x + 3.8, z + (wall - z) * 3.8 / far), (-R, wall), (0, 0)], color=colour, width=1.1)
        eye(c, (x, z), angle, 3.1)
        c.point((-R, wall), color=colour, r=2.2)
    c.point((0, 0), r=2.2)
    for (x, z), words in zip([q[0] for q in lines], ("20° above", "level", "20° below"), strict=True):
        c.text((x - 4, z), words, pos="left", gap=0)
    c.text((-R + 5.5, UP + 0.4), f"{READ[0]:.1f}", pos="above right", color=PUSH, gap=1)
    c.text((-R - 1, 0), "100.0", pos="above left", color=WATER, gap=4)
    c.text((-R + 5.5, -DOWN - 0.4), f"{READ[2]:.1f}", pos="below right", color=PUSH, gap=1)
