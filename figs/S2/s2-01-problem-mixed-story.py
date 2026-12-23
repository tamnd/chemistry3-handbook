"""S2, Chapter 1, fig:pud-problem-mixed-story. Four pictures of the story of the puddle in the wrong order."""

from _s2 import DUST, YARD, YARD_LINE, box, cards, cloud, drop, page, pool, rim, the_sun

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-problem-mixed-story", size=(FULL, 1.7), kind="story",
        alt="Four cards. A: a small puddle inside a ring of dust, under the Sun. B: a cloud and rain. C: a dry ring of dust under the Sun, with no water. "
            "D: a large puddle.")
def problem_mixed_story(c):
    page(c, FULL, 1.7)
    for k, a in enumerate(cards(c, 1.7, "ABCD")):
        a.shape(box(-1.32, -0.1, 1.32, 1.35, 0.14), YARD, YARD_LINE, 1.1)
        g = a.sub((0, 0.6), 1.12)
        if k in (0, 2):
            q = rim(1.0)
            g.shape(q, "#EBDBB9", None)
            g.stroke([*q, q[0]], DUST, 2.6, soft=False)
            the_sun(a.sub((0.35, 2.2), 0.55))
        if k == 0:
            pool(g, rim(0.45), shine=False)
        elif k == 3:
            pool(g, rim(1.0))
        elif k == 1:
            cloud(a.sub((0.25, 1.95), 0.85), "#B9C1CB", "#5B6472")
            for x, y in ((-0.45, 1.6), (0.05, 1.7), (0.55, 1.6), (0.95, 1.7), (-0.2, 1.1), (0.35, 1.15), (0.85, 1.1), (-0.65, 1.05), (0.1, 0.55), (0.65, 0.6), (-0.4, 0.55)):
                drop(a, (x, y), 0.1)
