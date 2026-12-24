"""F7, Chapter 1, fig:kal-hinge. An arm of a star between two mirrors at 60, 72 and 70 degrees, with the pictures of the round."""

from _f7 import MIRROR, WRONG, page, tint
from _f7_01 import DARK, SHADE, cross, flat, hook, polar

from chb.figlib import FULL, figure

ARM = [(-0.1, 0), (-0.1, 0.55), (-0.3, 0.75), (-0.24, 0.81), (-0.1, 0.69), (-0.1, 0.9), (0, 1.0), (0.1, 0.9), (0.1, 0.69), (0.24, 0.81), (0.3, 0.75), (0.1, 0.55), (0.1, 0)]


@figure("f7-01-hinge-of-two-mirrors", size=(FULL, 2.3), kind="drawing",
        alt="Three rounds from the top, each with two orange mirrors at the bottom and a dark arm of a star between them. At 60 degrees the pale pictures make a star with six arms, and at 72 degrees one with five. At 70 degrees five arms leave a red gap of 10 degrees behind the hinge.")
def hinge(c):
    page(c, FULL, 2.3)
    for k, angle in enumerate((60, 72, 70)):
        at, many = (2.3 + 4.43 * k, 3.35), int(360 // angle)
        order = [0]
        for step in range(1, many):
            order.append((step + 1) // 2 * (1 if step % 2 else -1))
        rest = 360 - many * angle
        if rest:
            low = max(order) * angle + angle / 2 - 90
            c.path([at, *(polar(1.95, low + rest * j / 6, at) for j in range(7))], closed=True, color=None, fill=tint(WRONG, 0.65))
            assert rest == 10
        for j in order:
            c.path(flat(ARM, at, 1.6, 180 + angle * j), closed=True, color=DARK, fill=DARK if j == 0 else SHADE, width=0.7)
        for j in range(min(order), max(order) + 2):
            edge = angle * (j - 0.5) - 90
            real = j in (0, 1)
            c.segment(at, polar(2.1 if real else 1.95, edge, at), color=MIRROR, width=2.8 if real else 0.7, dash="solid" if real else "dashed")
        c.label((at[0] - 0.35, 0.4), f"{angle}^\\circ", pos="center")
        (cross if rest else hook)(c, (at[0] + 0.5, 0.4))
