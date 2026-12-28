"""T4, Chapter 9, fig:crk-how-far-ethane-goes. The share of the ethane that can become ethene, against the temperature, with and without steam."""

from _t4_09 import FEED, FULL, GREY, STEAM, constant, dot, ethane, figure, graph, page, says, words

H = 3.1
TS = [500 + 5 * k for k in range(101)]


@figure("t4-09-how-far-ethane-goes", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two rising curves of the share of ethane that can become ethene at 2 bar, from 500 to 1000 degrees. Without steam the curve starts near 3 "
            "percent and is at 73 percent at 850 degrees. With one steam for each ethane it is a little higher, 80 percent at 850 degrees.")
def views(c):
    page(c, FULL, H)
    g = graph(c, (1.3, 1.35, 12.2, 6.8), (500, 1000), (0, 100), [500, 600, 700, 800, 900, 1000], [0, 20, 40, 60, 80, 100], "temperature in °C", r"share of the ethane that can react, in \%")
    for n, ink in ((0, FEED), (1, STEAM)):
        c.path([g(t, 100 * ethane(t, 2, n)) for t in TS], color=ink, width=1.9)
    c.path([g(850, 0), g(850, 100 * ethane(850, 2, 1))], color=GREY, width=0.9, dash="dashed")
    a, b = 100 * ethane(850, 2), 100 * ethane(850, 2, 1)
    assert (round(a), round(b)) == (73, 80) and 2.2 < constant("ethene", 850) < 2.3
    dot(c, *g(850, a), colour=FEED)
    dot(c, *g(850, b), colour=STEAM)
    words(c, *g(862, 66), r"73 \%", pos="right", colour=FEED)
    words(c, *g(838, 86), r"80 \%", pos="left", colour=STEAM)
    words(c, *g(655, 45), ["with one steam", "for each ethane"], pos="left", colour=STEAM)
    words(c, *g(745, 35), "ethane alone", pos="right", colour=FEED)
    says(c, 13.2, 0.25, "computed for 2 bar")
