"""F3, Chapter 11, fig:man-inside-and-between. The two scatters as two arrows beside the results for the iodine."""

from _f3_11 import IN, NINE, OUT, S_IN, S_OUT, mean, ordered, tint

from chb.figlib import FULL, figure


@figure("f3-11-inside-and-between", size=(FULL, 2.9), kind="graph",
        alt="Nine columns of three dots, one for each laboratory, in the order of their means, on an axis from 90 to 210. A short arrow of 6.4 "
            "stands beside one column. A long arrow of 27.6 begins at the mean of all laboratories, 138, and goes up.")
def inside_and_between(c):
    def y(v):
        return 2.9 * (v - 90) / 125
    left, right = 0.0, 6.0
    c.segment((left, y(90)), (left, y(212)), width=0.6)
    for t in range(100, 211, 20):
        c.tick((left, y(t)), direction=(1, 0))
        c.label((left, y(t)), str(t), pos="left", size="footnotesize", tick=True, gap=3)
    c.text((left, y(214)), "iodine, mg in 1 kg", pos="above right", gap=0)
    middle = mean(mean(v) for v in NINE.values())
    c.segment((left, y(middle)), (right, y(middle)), color="muted", width=0.7, dash="dashed")
    for k, (name, v) in enumerate(ordered(NINE)):
        x = 0.35 + 0.56 * k
        c.segment((x - 0.17, y(mean(v))), (x + 0.17, y(mean(v))), color=OUT, width=1.4)
        for r in v:
            c.point((x, y(r)), color=IN, r=2.5)
        c.text((x, y(90) - 0.1), name, pos="center", size="footnotesize")
        if name == "L139":
            c.arrow((x + 0.26, y(mean(v))), (x + 0.26, y(mean(v) + S_IN)), color=IN, width=1.6)
            c.label((x + 0.26, y(mean(v) + S_IN / 2)), r"s_\mathrm{r} = 6.4", pos="right", color=IN, gap=5)
    x = 5.45
    c.arrow((x, y(middle)), (x, y(middle + S_OUT)), color=OUT, width=1.8)
    c.label((x, y(middle + S_OUT / 2)), r"s_\mathrm{L} = 27.6", pos="right", color=OUT, gap=6)
    c.text((x, y(middle)), "mean of all", pos="below right", gap=3, size="footnotesize", color="muted")
    assert tint
