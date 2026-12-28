"""B2, Chapter 14, data one day."""

from _b2_14 import BLOOD, day, graph, page, words

from chb.figlib import FULL, figure

H = 3.0


@figure("b2-14-data-one-day", size=(FULL, H), kind="graph",
        alt="Two curves of glucose against the hour. A is flat near 4.3 mmol/L until seven and has several hills in the day. B lies near 5 at night and has other hills.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 1440), (0, 10), (1.1, 1.3, 13.1, 6.7), [120 * k for k in range(13)], (0, 2, 4, 6, 8, 10), "hour of the day", "glucose, mmol/L", xl=[str(2 * k) for k in range(13)], down=0.9)
    for name, ink, dash in (("A", BLOOD, "solid"), ("B", "#1D4ED8", "dashed")):
        c.path([f(m, g) for m, g in day(name)], color=ink, width=1.7, dash=dash)
    for k, (t, ink, dash) in enumerate((("A", BLOOD, "solid"), ("B", "#1D4ED8", "dashed"))):
        c.segment((9.6 + 1.7 * k, 7.0), (10.3 + 1.7 * k, 7.0), color=ink, width=1.8, dash=dash)
        words(c, 10.45 + 1.7 * k, 7.0, t, ink, pos="right")
