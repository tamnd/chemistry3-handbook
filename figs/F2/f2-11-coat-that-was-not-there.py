"""F2, Chapter 11, fig:air-coat. What the person wore, what the agreement asks for, and three kinds of cloth."""

from _f2_01 import person
from _f2_11 import GLASS, GOOD, HOT, tint
from _f2_label import flame

from chb.figlib import FULL, figure

FLOOR = 0.35


@figure("f2-11-coat-that-was-not-there", size=(FULL, 2.75), kind="drawing",
        alt="Left: a person in a sweatshirt of synthetic cloth, with safety glasses and thin gloves and without a coat. Middle: a person in a closed white coat that does not go on burning, with eye protection, gloves, clothes of cotton under the coat, long "
            "trousers and closed shoes. Right: three pieces of cloth over a small flame. Synthetic cloth melts and sticks to the skin. Cotton does not melt, but it can catch fire. Flame-resistant "
            "cloth does not go on burning.")
def coat(c):
    c.view(0, 13.4, 0, 6.95)
    arms = [[(0.1, 0.7), (0.17, 0.56), (0.19, 0.42)], [(-0.1, 0.7), (-0.17, 0.56), (-0.19, 0.42)]]
    h = 4.9
    c.text((1.5, 6.6), r"\strut on the day", gap=0, color="mutedtext")
    person(c, 1.5, FLOOR, h, cloth=HOT, arms=arms, legs=0.13)
    c.text((1.5, 6.13), r"\strut synthetic cloth,", gap=0)
    c.text((1.5, 5.68), r"\strut thin gloves, no coat", gap=0)
    for s in (-1, 1):
        c.circle((1.5 + 0.19 * h * s, FLOOR + 0.415 * h), 0.034 * h, fill=tint(GLASS, 0.6), color=GLASS, width=0.7)
        c.circle((1.5 + 0.042 * h * s, FLOOR + 0.868 * h), 0.17, fill=tint(GLASS, 0.75), color=GLASS, width=1.4)
    x = 5.0
    c.text((x + 1.0, 6.6), r"\strut what is asked for today", gap=0, color="mutedtext")
    person(c, x, FLOOR, h, cloth="white", arms=arms, legs=0.13)

    def p(u, v):
        return (x + h * u, FLOOR + h * v)
    # the coat: long, closed, with sleeves down to the gloves
    for s in (-1, 1):
        c.path([p(0.06 * s, 0.69), p(0.105 * s, 0.69), p(0.17 * s, 0.56), p(0.187 * s, 0.45)], color="ink", width=12.2)
        c.path([p(0.06 * s, 0.69), p(0.105 * s, 0.69), p(0.17 * s, 0.56), p(0.187 * s, 0.452)], color="white", width=10.4)
        c.circle(p(0.19 * s, 0.415), 0.037 * h, fill=GLASS, color="ink", width=0.7)
    c.path([p(-0.12, 0.36), p(-0.155, 0.25), p(0.155, 0.25), p(0.12, 0.36), p(0.13, 0.55), p(0.12, 0.7), p(0.06, 0.765), p(-0.06, 0.765), p(-0.12, 0.7), p(-0.13, 0.55)], closed=True, fill="white",
           color="ink", width=0.9)
    c.segment(p(0, 0.76), p(0, 0.25), color="ink", width=0.7)
    for k in range(5):
        c.circle(p(0.018, 0.7 - 0.095 * k), 0.035, fill="ink", color=None)
    for s in (-1, 1):
        c.circle(p(0.042 * s, 0.868), 0.17, fill=tint(GLASS, 0.75), color=GLASS, width=1.4)
    for v, u, words in ((0.868, 0.09, "eye protection"), (0.68, 0.15, "closed coat, does"), (0.59, 0.02, "not go on burning,"), (0.5, 0.02, "cotton under it"), (0.415, 0.23, "gloves"), (0.17, 0.1, "long trousers"), (0.03, 0.14, "closed shoes")):
        if u != 0.02:
            c.segment(p(u, v), (x + 1.28, FLOOR + h * v), color="mutedtext", width=0.6)
        c.text((x + 1.33, FLOOR + h * v), r"\strut " + words, pos="right", gap=0)
    for i, (colour, lines) in enumerate(((HOT, ("synthetic: melts and", "sticks to the skin")), ("#D8CBB0", ("cotton: does not melt,", "but can catch fire")), (GOOD, ("flame-resistant: does", "not go on burning")))):
        y = 5.55 - 2.05 * i
        a = 9.75
        c.polygon([(a, y - 0.35), (a + 0.62, y - 0.35), (a + 0.62, y + 0.75), (a, y + 0.75)], fill=tint(colour, 0.35), color="ink", width=0.8)
        flame(c, a + 0.31, y - 1.0, 0.55)
        for k, words in enumerate(lines):
            c.text((a + 0.75, y + 0.42 - 0.46 * k), r"\strut " + words, pos="right", gap=0)
        if i == 0:
            for k, d in ((0.12, 0.2), (0.32, 0.32), (0.5, 0.16)):
                c.path([(a + k, y - 0.35), (a + k, y - 0.35 - d)], color=tint(colour, 0.2), width=3.0)
