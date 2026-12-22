"""F2, Chapter 1, fig:rsk-find-eight. A school bench with eight things that could hurt somebody, for the check of Section 1.1."""

from _f2_01 import CLOTH, FLOOR, OIL, STEEL, WATER, WOOD, bag, candle, flask, person, puddle, table, tint

from chb.figlib import FULL, figure


@figure("f2-01-find-eight", size=(FULL, 3.0), kind="drawing",
        alt="A school room with a bench. A large bottle stands half over the edge of a high shelf. On the bench stand a bottle with no label, an open bottle "
            "beside a burning candle and a sandwich between the bottles. The cable of a hot plate hangs down where people walk. "
            "Water lies on the floor, a bag lies in front of the door, and the safety glasses hang on the wall while a learner bends over the bench.")
def find_eight(c):
    c.view(0, 13.4, 0, 7.6)
    f = FLOOR
    c.segment((0, f), (13.4, f), width=0.9)
    # the door, with a bag before it
    c.polygon([(11.1, f), (13.1, f), (13.1, 6.1), (11.1, 6.1)], fill=tint(OIL, 0.88), width=1.0)
    c.circle((11.4, 3.1), 0.1, fill="ink", color=None)
    bag(c, 12.0, f, 1.25, 0.95)
    # the shelf
    c.polygon([(0.5, 5.75), (4.6, 5.75), (4.6, 5.9), (0.5, 5.9)], fill=tint(WOOD, 0.45), width=0.8)
    for x in (1.0, 3.8):
        c.path([(x, 5.75), (x, 5.2), (x + 0.45, 5.75)], width=1.0, color=WOOD)
    flask(c, 1.2, 5.92, 0.6, 1.05, colour=WATER, label="~")
    flask(c, 2.0, 5.92, 0.6, 1.05, colour=OIL, label="~")
    flask(c, 4.55, 5.92, 1.0, 1.4, colour=WATER, fill=0.68, label="~")
    # the safety glasses on their hook
    c.circle((9.7, 5.75), 0.06, fill="ink", color=None)
    c.path([(9.35, 5.05), (9.7, 5.72), (10.05, 5.05)], width=0.9, color=STEEL)
    c.rounded_rect(9.12, 4.6, 10.28, 5.1, 0.2, fill=tint(WATER, 0.7), width=1.2)
    c.path([(9.58, 4.6), (9.7, 4.82), (9.82, 4.6)], width=1.0)
    # the bench and what stands on it
    t = 2.75
    table(c, 0.4, 8.9, t, floor=f, thick=0.2)
    c.rounded_rect(1.75, t, 3.15, t + 0.36, 0.06, fill=tint(STEEL, 0.5), width=0.9)
    c.rounded_rect(1.9, t + 0.36, 3.0, t + 0.45, 0.03, fill="#B3471B", color=None)
    c.path([(1.8, t + 0.15), (1.52, t + 0.1), (1.45, t - 0.8), (1.75, t - 1.65), (2.7, t - 1.75), (3.3, t - 1.1), (3.6, t - 0.3)], smooth=True, width=1.8)
    flask(c, 3.95, t, 0.7, 1.35, colour="#5B3E8C", fill=0.55, k=0.75)
    # bread
    c.path([(4.55, t + 0.05), (5.65, t + 0.05), (5.65, t + 0.2), (4.55, t + 0.2)], closed=True, fill="#E3C48E", color=WOOD, width=0.8)
    c.path([(4.5, t + 0.2), (5.7, t + 0.2), (5.7, t + 0.3), (4.5, t + 0.3)], closed=True, fill=tint(CLOTH[3], 0.4), color=CLOTH[3], width=0.6)
    c.path([(4.55, t + 0.3), (5.65, t + 0.3), (5.55, t + 0.48), (4.65, t + 0.48)], closed=True, fill="#E3C48E", color=WOOD, width=0.8)
    flask(c, 6.25, t, 0.72, 1.15, colour=OIL, fill=0.6, cap=False, neck=0.55, label="~")
    c.segment((6.95, t + 0.02), (7.65, t + 0.02), width=2.0, color=STEEL)
    candle(c, 7.3, t + 0.03, 0.65, 0.24, 0.62)
    # water on the floor
    puddle(c, 5.4, f + 0.02, 2.4, 0.22)
    # the learner, with no glasses
    person(c, 9.55, f, 4.0, cloth=CLOTH[0], arms=[[(-0.1, 0.7), (-0.22, 0.62), (-0.42, 0.71)], [(0.12, 0.7), (0.18, 0.55), (0.13, 0.44)]], lean=-0.05)
