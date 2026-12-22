"""F3, Chapter 11, fig:man-problem-two-parts. Two trials with the two scatters exchanged."""

from _f3_11 import IN, split

from chb.figlib import FULL, figure

ONE = [[104, 91, 97, 110], [95, 106, 100, 88], [109, 99, 92, 103], [90, 101, 108, 98], [102, 94, 111, 97]]
TWO = [[92, 94, 93, 91], [108, 107, 109, 108], [99, 98, 100, 98], [112, 110, 111, 111], [89, 88, 90, 88]]


@figure("f3-11-problem-two-parts", size=(FULL, 2.2), panels=2, cols=2, kind="graph",
        alt="Two panels with five columns of four dots. In the first the four dots of each column spread over 15 to 20 units, and all columns lie at the "
            "same height. In the second the four dots of a column nearly touch, and the columns lie at five heights from 89 to 111.")
def problem_two_parts(a, b):
    r, _, between, _ = split(dict(enumerate(ONE)))
    assert r > 6 and between < 2
    r, _, between, _ = split(dict(enumerate(TWO)))
    assert r < 1.2 and between > 9
    for c, trial, name in ((a, ONE, "trial 1"), (b, TWO, "trial 2")):
        c.segment((0, 0), (0, 2.2), width=0.6)
        c.segment((0, 0), (2.7, 0), width=0.6)
        for t in (90, 100, 110):
            c.tick((0, 2.2 * (t - 85) / 30), direction=(1, 0))
            c.label((0, 2.2 * (t - 85) / 30), str(t), pos="left", size="footnotesize", tick=True, gap=3)
        for k, four in enumerate(trial):
            for v in four:
                c.point((0.4 + 0.5 * k, 2.2 * (v - 85) / 30), color=IN, r=2.8)
            c.text((0.4 + 0.5 * k, -0.18), "ABCDE"[k], pos="center", size="footnotesize")
        c.caption = name
