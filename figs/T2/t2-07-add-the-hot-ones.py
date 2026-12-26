"""T2, Chapter 7, fig:hxr-add-the-hot-ones. Two hot streams, and the one hot curve that they make together."""

from _t2_07 import FULL, HEAT, MARK, STILL, composite, figure, graph, page, says, words


@figure("t2-07-add-the-hot-ones", size=(FULL, 3.1), kind="graph",
        alt="Left: two lines of temperature against heat, H1 from 60 to 180 degrees over 360 kilowatts and after it H2 from 30 to 150 over 180 kilowatts. Right: one bent curve from 30 degrees "
            "at 0 over 60 at 45 and 150 at 450 to 180 degrees at 540 kilowatts.")
def views(c):
    page(c, FULL, 3.1)
    for x, title in ((1.4, "one after the other"), (8.1, "together")):
        words(c, x + 2.5, 7.4, title)
    g = graph(c, (1.4, 1.5, 6.4, 6.3), (0, 560), (0, 200), [0, 180, 540], [0, 60, 100, 150, 180], "heat in kW", "°C")
    c.path([g(0, 30), g(180, 150)], color=STILL, width=2.4)
    c.path([g(180, 60), g(540, 180)], color=HEAT, width=2.4)
    words(c, *g(120, 145), "H2", colour=STILL)
    words(c, *g(420, 165), "H1", colour=HEAT)
    h = graph(c, (8.1, 1.5, 13.1, 6.3), (0, 560), (0, 200), [0, 45, 450], [0, 30, 60, 100, 150, 180], "heat in kW", "°C")
    pts = composite("hot")
    c.path([h(*p) for p in pts], color=HEAT, width=2.6)
    for p in pts:
        c.circle(h(*p), 0.09, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
    words(c, *h(300, 80), "both, 4.5 kW/K", colour=HEAT)
    words(c, *h(440, 172), "only H1", pos="left", colour=HEAT)
    words(c, *h(60, 25), "only H2", pos="right", colour=STILL)
    says(c, 13.2, 0.2, "computed")
