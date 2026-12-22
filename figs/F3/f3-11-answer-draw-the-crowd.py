"""F3, Chapter 11, fig:man-answer-draw-the-crowd. Two drawings with the same s_R, one with large houses and one with large repeats."""

from _f3_11 import IN, OUT, mean, near, split

from chb.figlib import FULL, figure

FAR = [[53.4, 55.5, 54.2, 54.9], [46.2, 47.9, 48.0, 46.7], [52.0, 51.1, 50.1, 50.4], [45.8, 44.9, 46.6, 47.1]]
WIDE_ONES = [[45.1, 54.6, 50.3, 48.8], [53.2, 46.9, 55.3, 49.4], [51.9, 44.0, 49.7, 53.1], [55.6, 47.6, 52.4, 45.9]]


@figure("f3-11-answer-draw-the-crowd", size=(FULL, 2.2), panels=2, cols=2, kind="graph",
        alt="Two panels with four columns of four dots on an axis from 42 to 58. Left: narrow columns at four heights. Right: wide columns, all at nearly "
            "the same height.")
def answer_draw_the_crowd(a, b):
    r, _, between, both = split(dict(enumerate(FAR)))
    assert near(r, 0.8, 0) and near(between, 4, 0) and near(both, 4, 0)
    r, _, between, both = split(dict(enumerate(WIDE_ONES)))
    assert near(r, 4, 0) and between < 1.5
    for c, trial, name in ((a, FAR, r"$s_\mathrm{r} = 1$, $s_\mathrm{L} = 4$"), (b, WIDE_ONES, r"$s_\mathrm{r} = 4$, $s_\mathrm{L} = 1$")):
        def y(v):
            return 2.2 * (v - 42) / 16
        c.segment((0, 0), (0, 2.2), width=0.6)
        c.segment((0, y(50)), (2.5, y(50)), color="muted", width=0.7, dash="dashed")
        for t in (45, 50, 55):
            c.tick((0, y(t)), direction=(1, 0))
            c.label((0, y(t)), str(t), pos="left", size="footnotesize", tick=True, gap=3)
        for k, four in enumerate(trial):
            x = 0.4 + 0.6 * k
            c.segment((x - 0.16, y(mean(four))), (x + 0.16, y(mean(four))), color=OUT, width=1.4)
            for v in four:
                c.point((x, y(v)), color=IN, r=2.8)
        c.caption = name
