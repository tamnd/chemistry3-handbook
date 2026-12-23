"""S15, Chapter 12, fig:sig-lab-hundred-drops. The things of the lab with a hundred drops."""

from _s15 import STRUT, WATER, open_cup, page, pocket_scale

from chb.figlib import FULL, figure, tint


@figure("s15-12-lab-hundred-drops", size=(FULL, 2.0), kind="drawing",
        alt=("A glass with a little water on the left. In the middle a small cup on a pocket scale that shows 0.05 g, with a syringe upright "
             "over it, its tip down, and one drop that falls. The words say no needle, no cap."))
def draw(c):
    page(c, FULL, 2.0)
    open_cup(c, 2.2, 0.75, w=2.1, h=2.4, level=0.35)
    c.text((2.2, 0.3), STRUT + "water, 50 mL")
    top = pocket_scale(c, 7.0, 0.65, "0.05 g", w=3.2)
    open_cup(c, 7.0, top, w=1.9, h=0.75, level=0.12)
    c.text((7.0, 0.3), STRUT + "scale with steps of 0.01 g")
    c.path([(6.65, 3.1), (6.92, 2.95), (6.92, 2.72), (7.08, 2.72), (7.08, 2.95), (7.35, 3.1), (7.35, 4.35), (6.65, 4.35)], closed=True, color=None, fill=tint(WATER, 0.72))
    c.path([(6.65, 4.65), (6.65, 3.1), (6.92, 2.95), (6.92, 2.72), (7.08, 2.72), (7.08, 2.95), (7.35, 3.1), (7.35, 4.65)], width=1.1)
    c.segment((6.45, 4.65), (7.55, 4.65), width=1.6)
    c.path([(6.67, 4.25), (7.33, 4.25), (7.33, 4.38), (6.67, 4.38)], closed=True, width=0.7, fill=tint("ink", 0.4))
    c.path([(6.9, 4.38), (7.1, 4.38), (7.1, 4.9), (6.9, 4.9)], closed=True, width=0.8, fill=tint("ink", 0.85))
    c.segment((6.6, 4.93), (7.4, 4.93), width=2.2)
    for k in range(5):
        c.segment((7.35, 3.25 + 0.2 * k), (7.18, 3.25 + 0.2 * k), width=0.6)
    c.path([(7.0, 2.6), (7.09, 2.42), (7.0, 2.33), (6.91, 2.42)], closed=True, color=WATER, width=0.8, fill=tint(WATER, 0.5))
    c.text((7.9, 3.75), STRUT + "syringe: no needle, no cap", pos="right")
    c.text((8.3, 1.9), STRUT + "small, light cup", pos="right")
    c.text((7.3, 2.5), STRUT + "one drop", pos="right")
