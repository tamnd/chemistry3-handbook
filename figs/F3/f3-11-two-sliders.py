"""F3, Chapter 11, fig:man-two-sliders. Six simulated laboratories for three settings of the two scatters."""

from _f3_11 import IN, OUT, mean, six

from chb.figlib import FULL, figure

SETTINGS = ((8, 1), (5, 5), (1, 8))


@figure("f3-11-two-sliders", size=(FULL, 2.35), kind="graph",
        alt="Three graphs side by side with six columns of three dots, on axes from 75 to 125. On the left the dots of each column lie far apart and "
            "the marks of the means are nearly level. In the middle both scatters are equal. On the right the three dots of a "
            "column nearly touch, and the columns stand at very different heights.")
def two_sliders(c):
    def y(v):
        return 2.1 * (v - 78) / 40
    for k, (inside, between) in enumerate(SETTINGS):
        x0 = 2.3 * k
        c.segment((x0, y(80)), (x0, y(118)), width=0.6)
        for t in (80, 90, 100, 110):
            c.tick((x0, y(t)), direction=(1, 0))
            c.label((x0, y(t)), str(t), pos="left", size="footnotesize", tick=True, gap=3)
        c.segment((x0, y(100)), (x0 + 1.8, y(100)), color="muted", width=0.6, dash="dashed")
        for i, v in enumerate(six(inside, between)):
            x = x0 + 0.22 + 0.27 * i
            c.segment((x - 0.1, y(mean(v))), (x + 0.1, y(mean(v))), color=OUT, width=1.4)
            for r in v:
                c.point((x, y(r)), color=IN, r=2.1)
        c.label((x0 + 0.9, y(118)), rf"s_\mathrm{{r}} = {inside}", pos="above", color=IN, gap=11)
        c.label((x0 + 0.9, y(118)), rf"s_\mathrm{{L}} = {between}", pos="above", color=OUT, gap=0)
