"""S2, Chapter 4, fig:boa-pond-in-winter. A pond with ice at the top and fish under it."""

from _s2 import CM, INK, SKY, Art, box, ground, page, person, spline, tube
from _s2_04 import SEA, fish, plant

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


def hat(a, color="#3E9B5B"):
    """A hat of wool on the head of a person."""
    a.shape(spline([(-1.12, 5.62), (-1.05, 6.2), (-0.6, 6.68), (0, 6.82), (0.6, 6.68), (1.05, 6.2), (1.12, 5.62), (0, 5.8)]), color, INK, 1.2)
    a.shape(tube([(-1.1, 5.66), (0, 5.84), (1.1, 5.66)], 0.36), "#F6D465", INK, 1.1)
    a.dot((0, 6.92), 0.24, "#F6D465", INK, 1.1)


@figure("s2-04-pond-in-winter", size=(FULL, 3.6), kind="drawing",
        alt="A winter day. Mai, the grandfather and Sam, all with warm hats, stand hand in hand on a path with snow beside it. Next to them the ground is cut open "
            "and shows a pond: ice at the top, and under it water with three fish and green plants.")
def pond_in_winter(c):
    page(c, FULL, 3.6)
    a, h = Art(c), CM * 3.6 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, floor=4.6, wall=SKY, under="#A9825A")
    a.shape(box(0.05, 4.3, 5.6, 4.62, 0.1), "#FFFFFF", None)
    a.shape(box(0.5, 4.28, 4.9, 4.6, 0.06), "#D9C7A3", "#A9825A", 1.0)
    pond = [(5.7, 4.6), (6.0, 2.9), (6.9, 1.3), (8.6, 0.65), (10.6, 0.7), (12.2, 1.4), (12.9, 2.9), (13.1, 4.6)]
    a.shape(spline(pond, closed=False), SEA, "#6E5230", 1.6)
    for x, y, k in ((8.0, 0.85, 1.7), (11.2, 0.95, 2.1), (9.7, 0.65, 1.1)):
        plant(Art(c, (x, y)), k)
    for x, y, s, t in ((7.5, 2.75, 0.55, False), (10.2, 2.3, 0.66, False), (9.3, 1.7, 0.45, True)):
        fish(Art(c, (x, y), s, flip=t))
    a.made(box(5.72, 4.0, 13.05, 4.72, 0.1), "ice", seed=6)
    for x, y in ((6.3, 8.2), (8.4, 7.2), (10.6, 8.0), (12.6, 6.6), (7.2, 6.0), (11.4, 5.9), (0.5, 8.4), (9.6, 5.6), (4.9, 8.5)):
        a.dot((x, y), 0.09, "#FFFFFF", "#9FCFE6", 0.7)
    hat(person(c, "mai", (1.05, 4.5), 0.42, left=(-0.95, 2.0), right=(1.3, 2.4), look=(0.9, -0.6)), "#8E4FA3")
    hat(person(c, "sam", (4.45, 4.5), 0.42, left=(-1.3, 2.4), right=(0.95, 2.0), look=(0.9, -0.6)), "#3E9B5B")
    hat(person(c, "grandfather", (2.75, 4.5), 0.42, left=(-2.0, 1.85), right=(2.0, 1.85), look=(0.9, -0.6)), "#5B6472")
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
