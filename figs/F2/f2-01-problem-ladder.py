"""F2, Chapter 1, fig:rsk-problem-ladder. One bottle and three ways to bring it down from a shelf."""

from _f2_01 import CLOTH, FLOOR, HOT, STEEL, WOOD, flask, person, tint

from chb.figlib import FULL, figure


@figure("f2-01-problem-ladder", size=(FULL, 2.75), panels=3, kind="drawing",
        alt="Three drawings of one bottle and a shelf. A: a person stands on a chair with wheels and reaches up with both hands. B: a person stands on a step with a "
            "wide foot and takes the bottle with one hand, and the other hand holds a rail. C: the bottle stands on a low shelf, and the person stands on the floor.")
def problem_ladder(a, b, d):
    for c, cap, y in ((a, "a chair with wheels", 4.95), (b, "a step with a wide foot", 4.95), (d, "a lower shelf", 2.05)):
        c.view(-1.9, 2.5, 0.2, 6.6)
        c.caption = cap
        c.segment((-1.9, FLOOR), (2.5, FLOOR), width=0.9)
        c.polygon([(1.2, FLOOR), (1.32, FLOOR), (1.32, 6.0), (1.2, 6.0)], fill=tint(WOOD, 0.5), width=0.6)
        for s in (2.05, 3.5, 4.95):
            c.polygon([(1.2, s - 0.13), (2.45, s - 0.13), (2.45, s), (1.2, s)], fill=tint(WOOD, 0.45), width=0.7)
        flask(c, 1.75, y, 0.62, 0.95, colour=HOT, fill=0.6, k=0.7)
    # the chair
    s = 1.45
    a.rounded_rect(-1.0, s - 0.14, 0.5, s, 0.05, fill=tint(CLOTH[1], 0.4), width=0.8)
    a.path([(-1.0, s), (-1.12, s + 1.35)], width=2.2, color=CLOTH[1])
    a.segment((-0.25, s - 0.14), (-0.25, 0.72), width=2.0, color=STEEL)
    a.path([(-0.95, 0.6), (-0.25, 0.75), (0.45, 0.6)], width=1.6, color=STEEL)
    for x in (-0.95, -0.25, 0.45):
        a.circle((x, 0.48), 0.12, fill="ink", color=None)
    person(a, -0.2, s, 2.75, cloth=CLOTH[0], arms=[[(0.1, 0.7), (0.3, 0.98), (0.48, 1.27)], [(-0.1, 0.7), (0.05, 1.0), (0.42, 1.2)]])
    # the step
    for k in range(3):
        b.polygon([(-1.2 + 0.4 * k, FLOOR + 0.5 * k), (1.0, FLOOR + 0.5 * k), (1.0, FLOOR + 0.5 * k + 0.5), (-1.2 + 0.4 * k, FLOOR + 0.5 * k + 0.5)],
                  fill=tint(STEEL, 0.72), width=0.9)
    top = FLOOR + 1.5
    b.path([(-1.3, FLOOR + 0.1), (-1.3, 3.5), (-1.0, 3.5)], width=1.4, color=STEEL)
    person(b, 0.35, top, 2.75, cloth=CLOTH[0], arms=[[(0.1, 0.7), (0.22, 0.9), (0.36, 1.18)], [(-0.1, 0.7), (-0.3, 0.68), (-0.55, 0.64)]])
    # on the floor
    person(d, 0.0, FLOOR, 2.75, cloth=CLOTH[0], arms=[[(0.1, 0.7), (0.24, 0.66), (0.48, 0.75)], [(-0.1, 0.7), (-0.16, 0.56), (-0.1, 0.45)]])
