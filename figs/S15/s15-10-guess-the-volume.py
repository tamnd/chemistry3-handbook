"""S15, Chapter 10, fig:lit-guess-the-volume. A spoon, a cup, a bottle and a bath."""

from _s15 import WATER, open_cup, page, spoon
from _s15_10 import words

from chb.figlib import FULL, figure, tint


@figure("s15-10-guess-the-volume", size=(FULL, 1.85), kind="drawing",
        alt="Four things for a guess: a spoon with about 5 mL, a cup with about 250 mL, a large bottle with 1.5 L, and a bath with about 150 L. They are not drawn to one scale.")
def draw(c):
    page(c, FULL, 1.85)
    spoon(c, 1.2, 2.2, w=1.8, full=False)
    open_cup(c, 4.7, 1.65, w=1.7, h=1.35, level=0.8)
    c.path([(7.45, 1.65), (8.75, 1.65), (8.75, 3.35), (8.32, 3.8), (8.32, 4.2), (7.88, 4.2), (7.88, 3.8), (7.45, 3.35)], closed=True, width=1.1, fill=tint(WATER, 0.85))
    c.rounded_rect(7.8, 4.2, 8.4, 4.45, 0.04, width=0.8, fill=tint("ink", 0.6))
    c.path([(9.9, 3.0), (10.15, 1.95), (10.5, 1.75), (12.6, 1.75), (12.95, 1.95), (13.2, 3.0)], closed=True, width=1.2, fill=tint(WATER, 0.85))
    c.segment((9.8, 3.0), (13.3, 3.0), width=2.0)
    for x, name, v in ((1.5, "a spoon", "5 mL"), (4.7, "a cup", "250 mL"), (8.1, "a large bottle", "1.5 L"), (11.55, "a bath", "150 L")):
        words(c, x, 1.1, [name, v])
