"""T1, Chapter 10, Section 3. A box fills while a fixed share leaves: the washing curve turned upside down."""

from _t1_10 import FULL, GREY, SALT, WATER, curve, dot, figure, math, page, plot, words

H = 3.1


@figure("t1-10-start-of-a-leaking-tank", size=(FULL, H), kind="graph",
        alt="The content in percent of its end against the time in mean times from 0 to 4. The curve rises from zero to 63 percent after one mean time, 86 after two and 95 after three. A dashed line marks the end at 100 percent. The distance between the curve and the dashed line is marked at one mean time: 37 percent are still missing.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.1, 10.4, 6.7), (0, 4.15), (0, 110), range(5), (0, 63, 86, 95), "Time, in mean times", "Content, percent of its end")
    c.segment(at(0, 100), at(4.15, 100), color=GREY, width=1.1, dash="dashed")
    curve(c, at, lambda t: 100 * (1 - math.exp(-t)), 0, 4.1, WATER)
    for t in (1, 2, 3):
        v = 100 * (1 - math.exp(-t))
        c.path([at(0, v), at(t, v), at(t, 0)], color="light", width=0.8)
        dot(c, at(t, v), WATER)
    c.path([at(1, 65.5), at(1, 99)], color=SALT, width=1.1, arrow="<->")
    words(c, at(0.94, 0)[0], at(0, 80)[1], [r"37 \%", "missing"], pos="left", colour=SALT)
    words(c, 10.8, at(0, 100)[1], ["the end: flow in", "times mean time"], pos="right", colour=GREY)
