"""F2, Chapter 1, fig:rsk-problem-bench. A bench for the problem: a tall flask, a cable, a bag on the floor and an open bottle."""

from _f2_01 import CLOTH, FLOOR, OIL, STEEL, WATER, bag, flask, person, table, tint, words

from chb.figlib import FULL, figure


@figure("f2-01-problem-bench", size=(FULL, 2.5), kind="drawing",
        alt="A bench. A, at the left edge: a tall narrow flask full of water. B: an open bottle of ethanol beside a hot plate. C: the cable of the hot plate crosses the way in front "
            "of the bench at the height of a knee. D: a bag on the floor. A learner comes from the right with a box in the arms and cannot see the floor.")
def problem_bench(c):
    c.view(0, 13.4, 0, 6.3)
    f, t = FLOOR, 2.7
    c.segment((0, f), (13.4, f), width=0.9)
    table(c, 0.6, 7.6, t, floor=f, thick=0.2)
    c.path([(0.72, t), (0.72, t + 2.3), (0.62, t + 2.42)], width=1.2)
    c.path([(1.12, t), (1.12, t + 2.3), (1.22, t + 2.42)], width=1.2)
    c.segment((0.72, t + 0.02), (1.12, t + 0.02), width=1.2)
    c.polygon([(0.75, t + 0.04), (1.09, t + 0.04), (1.09, t + 2.0), (0.75, t + 2.0)], fill=tint(WATER, 0.55), color=None)
    flask(c, 3.7, t, 1.5, 1.75, colour=OIL, fill=0.55, cap=False, neck=0.4, k=0.8, label="ethanol")
    c.rounded_rect(5.0, t, 6.6, t + 0.42, 0.06, fill=tint(STEEL, 0.5), width=0.9)
    c.rounded_rect(5.15, t + 0.42, 6.45, t + 0.52, 0.03, fill="#B3471B", color=None)
    c.path([(6.6, t + 0.2), (7.4, t + 0.1), (7.95, t - 0.5), (8.7, t - 1.05), (9.5, t - 1.0), (13.4, t - 0.1)], smooth=True, width=1.9)
    bag(c, 9.0, f, 1.2, 0.85)
    person(c, 11.3, f, 4.3, cloth=CLOTH[2], arms=[[(-0.1, 0.69), (-0.15, 0.56), (-0.27, 0.53)], [(0.1, 0.69), (0.02, 0.53), (-0.2, 0.5)]])
    c.rounded_rect(9.1, 2.7, 10.35, 4.1, 0.05, fill=tint(OIL, 0.6), width=1.0)
    for x, y, s in ((0.92, 5.65, "A"), (3.7, 5.0, "B"), (7.8, 3.05, "C"), (8.05, 0.8, "D")):
        words(c, x, y, s, size="normalsize", color="#B3471B")
