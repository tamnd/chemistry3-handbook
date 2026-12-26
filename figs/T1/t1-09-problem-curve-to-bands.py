"""T1, Chapter 9, a problem. The loss for 6 percent of oxygen, and an empty band."""

from _t1_09 import BACK, FULL, SMOKE, curve, excess_from, figure, loss, page, plot, rect, words

H = 3.2


@figure("t1-09-problem-curve-to-bands", size=(FULL, H), kind="graph",
        alt="Above: a graph of the loss in percent of the lower heating value against the temperature of the smoke from 25 to 250 degrees Celsius, for 6 percent of oxygen in the dry smoke, a line that is nearly straight and passes 4 percent at 100 degrees and 9.4 at 200. Below: an empty band from 0 to 100 percent with a mark at each ten.")
def way(c):
    page(c, FULL, H)
    e = excess_from(0.06)
    assert [round(loss(e, t), 1) for t in (100, 150, 200)] == [4.0, 6.7, 9.4]
    at = plot(c, (1.2, 3.1, 12.9, 6.95), (0, 250), (0, 12), (0, 50, 100, 150, 200, 250), (0, 2, 4, 6, 8, 10, 12), "temperature of the smoke, °C", "loss, percent of the lower value", grid=True)
    for v in (50, 100, 150, 200, 250):
        c.segment(at(v, 0), at(v, 12), color="light", width=0.6, layer=BACK)
    curve(c, at, lambda t: loss(e, t), 25, 244, SMOKE, 2.0)
    rect(c, 1.7, 0.75, 11.7, 1.6, width=1.2, fill="white")
    for v in range(0, 101, 10):
        c.segment((1.7 + v / 10, 0.62), (1.7 + v / 10, 0.75), width=0.8)
        words(c, 1.7 + v / 10, 0.32, str(v))
    words(c, 6.7, 1.17, "the heat of the gas, percent", colour="mutedtext")
