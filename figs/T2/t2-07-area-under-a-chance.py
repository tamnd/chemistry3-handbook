"""T2, Chapter 7, fig:hxr-area-under-a-chance. The area of the wall as the area under 1/(U step), for the co-flow case."""

from _t2_07 import BACK, FULL, HEAT, STILL, figure, graph, page, says, tint, words


@figure("t2-07-area-under-a-chance", size=(FULL, 3.0), kind="drawing",
        alt="A curve of the wall that each kilowatt needs, against the heat that has gone over from 0 to 167 kilowatts. It rises from 0.01 to 0.067 square metres per kilowatt. "
            "The surface below is cut into eight strips; the last one is the highest. Together they are 3.62 square metres.")
def views(c):
    page(c, FULL, 3.0)
    q, u = 167.2, 1.5
    f = lambda x: 1 / (u * (70 - 60 * x / q))                       # noqa: E731
    g = graph(c, (1.7, 1.5, 9.3, 6.4), (0, 170), (0, 0.07), [0, 40, 80, 120, 160], [0, 0.02, 0.04, 0.06], "heat that has gone over in kW", "wall for one kW, in m²")
    n = 8
    for i in range(n):
        a, b = q * i / n, q * (i + 1) / n
        pts = [g(a + (b - a) * k / 12, f(a + (b - a) * k / 12)) for k in range(13)]
        c.path([g(a, 0), *pts, g(b, 0)], closed=True, color=STILL, fill=tint(STILL, 0.88 - 0.06 * i), width=0.7, layer=BACK)
    c.path([g(q * i / 100, f(q * i / 100)) for i in range(101)], color=HEAT, width=2.4)
    words(c, 9.6, 5.6, ["the step is small,", "so much wall", "is needed here"], pos="right", colour=HEAT)
    words(c, 9.6, 2.6, ["all strips together:", "3.62 m²"], pos="right", colour=STILL)
    words(c, 2.0, 4.0, ["the step is large,", "so little wall is enough"], pos="right", colour="mutedtext")
    says(c, 13.2, 0.25, "computed")
