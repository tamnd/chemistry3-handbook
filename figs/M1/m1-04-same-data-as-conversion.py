"""M1, Chapter 4, fig:stg-same-data-as-conversion. The links that are missing for a thousand units, from the masses at 205 degrees Celsius."""

from _m1_04 import PEF, SOLID, dot, graph, page, words

from chb.figlib import FULL, figure


@figure("m1-04-same-data-as-conversion", size=(FULL, 2.7), kind="graph",
        alt="The missing links for a thousand units, from 0 to 20, against the time from 0 to 5 hours. Five dots fall: 17.7, 10.9, 8.9, 8.0 and 7.0.")
def missing(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 5), (0, 20), (1.6, 1.25, 11.6, 5.95), range(6), range(0, 21, 5), "time at 205 °C, h", "missing links for 1000 units")
    values = [(h, 1000 * PEF / m) for h, m in SOLID[205]]
    assert [round(v, 1) for _, v in values] == [17.7, 10.9, 8.9, 8.0, 7.0]
    c.path([f(h, v) for h, v in values], color="series5", width=0.9)
    for h, v in values:
        dot(c, f(h, v), "circle", "series5", 0.1)
        words(c, *f(h, v), f"{v:.1f}", pos="above right", gap=4)
    words(c, 11.5, 5.7, "computed from measured masses", "mutedtext", pos="left")
