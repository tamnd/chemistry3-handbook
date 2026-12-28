import math
import random

from _p8 import EDGE, GREY, STRUT, WATER, ball, page, tint

from chb.figlib import FILL, FULL, figure

COLOURS = "real"


@figure("p8-01-surface-has-entropy", size=(FULL, 2.4), kind="particles",
        alt="Left, a molecule among six neighbours with a small grey shadow around it. Right, a molecule in the top row with a much "
            "wider grey shadow that reaches into the air above.")
def entropy(c):
    page(c, FULL, 2.4)
    s = 0.95
    for x0, y0, edge, words in ((3.2, 3.3, False, "inside: little room"), (10.0, 3.0, True, "at the edge: more room")):
        rnd = random.Random(5)
        near = [(math.cos(math.radians(60 * q)), math.sin(math.radians(60 * q))) for q in range(6)]
        far = [(2 * math.cos(math.radians(60 * q)), 2 * math.sin(math.radians(60 * q))) for q in range(6)]
        far += [(math.sqrt(3) * math.cos(math.radians(30 + 60 * q)), math.sqrt(3) * math.sin(math.radians(30 + 60 * q)))
                for q in range(6)]
        for a, b in near + far:
            if edge and b > 0.1:
                continue
            ball(c, x0 + s * a, y0 + s * b, 0.38, WATER, 0.78, edge=EDGE)
        for _ in range(11):
            a = rnd.uniform(0, 2 * math.pi)
            r = rnd.uniform(0.2, 1.0)
            dx, dy = (0.62 * r * math.cos(a), 0.12 + 0.85 * r * abs(math.sin(a))) if edge else (0.13 * r * math.cos(a), 0.13 * r * math.sin(a))
            c.circle((x0 + dx, y0 + dy), 0.38, color=GREY, width=0.35, fill=tint(GREY, 0.8), layer=FILL)
        ball(c, x0, y0, 0.38, WATER, 0.1, edge=EDGE)
        c.text((x0, 0.45), STRUT + words)
    c.text((13.2, 5.6), STRUT + "air", pos="left", color=GREY)
