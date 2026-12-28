"""T4, Chapter 8: who made potash in 2024"""

from _t4_08 import bars, graph, GREY, page, POTASH_INK, says, words

from chb.figlib import FULL, figure

H = 2.7


@figure("t4-08-potash-by-country", size=(FULL, H), aspect="auto", kind="graph",
        alt="Bars that lie, in million tonnes of K2O for 2024: Canada 15, Russia 9, Belarus 7, China 6.3, Germany 3, Israel 2.4, Jordan 1.8, Laos 1.5, all others 2.0.")
def f(c):
    page(c, FULL, H)
    rows = (("Canada", 15.0), ("Russia", 9.0), ("Belarus", 7.0), ("China", 6.3), ("Germany", 3.0), ("Israel", 2.4), ("Jordan", 1.8), ("Laos", 1.5), ("all others", 2.0))
    assert abs(sum(v for _, v in rows) - 48) < 0.3
    f = graph(c, (0, 16), (0, len(rows)), (2.4, 1.5, 12.4, 6.5), (0, 2, 4, 6, 8, 10, 12, 14, 16), (), r"million tonnes in 2024, counted as $\mathrm{K_2O}$", "", down=0.75)
    for k, (name, much) in enumerate(rows):
        y = len(rows) - k - 0.5
        bars(c, f, 0, much, y - 0.32, y + 0.32, POTASH_INK if k < 4 else GREY)
        words(c, 2.25, f(0, y)[1], name, pos="left")
        words(c, f(much, y)[0] + 0.12, f(0, y)[1], f"{much:g}", pos="right")
    c.path([(12.7, f(0, 8.9)[1]), (12.9, f(0, 8.9)[1]), (12.9, f(0, 5.1)[1]), (12.7, f(0, 5.1)[1])], color=POTASH_INK, width=1.0)
    words(c, 12.6, f(0, 6.1)[1], ["more than", "three quarters"], pos="left", colour=POTASH_INK)
    says(c, 13.3, 0.35, "measured by an office, 2024 is estimated")
