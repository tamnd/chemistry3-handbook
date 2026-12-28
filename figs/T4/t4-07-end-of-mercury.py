"""T4, Chapter 7: the walls of the works of Europe in 2011, 2015 and 2025."""

from _t4_07 import bars, CHLORINE_INK, graph, GREY, MASS, page, ROUND, words, WRONG

from chb.figlib import FULL, figure

H = 2.6


@figure("t4-07-end-of-mercury", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three stacked bars for Europe. 2011: membrane 51, mercury 32, diaphragm 14, others 3 percent. 2015: membrane 64, mercury 20, diaphragm and others 16. 2025: membrane 82, diaphragm 10, others 8, mercury 0.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 3), (0, 100), (1.5, 0.95, 8.9, 5.6), (), (0, 25, 50, 75, 100), "", "share of what the works can make, percent")
    data = (("2011", (51, 32, 14, 3)), ("2015", (64, 20, 0, 16)), ("2025", (81.9, 0, 10.1, 8.0)))
    inks = (ROUND, WRONG, GREY, MASS)
    for k, (year, parts) in enumerate(data):
        low = 0
        for part, ink in zip(parts, inks):
            if part:
                bars(c, f, k + 0.2, k + 0.8, low, low + part, ink, 0.6)
                if part > 5:
                    words(c, *f(k + 0.5, low + part / 2), f"{part:.0f}")
            low += part
        words(c, f(k + 0.5, 0)[0], 0.55, year)
    for y, text, ink in ((2.2, "membrane", ROUND), (3.3, "mercury: 2025 none", WRONG), (4.4, "diaphragm", GREY), (5.2, "others (2015: with diaphragm)", MASS)):
        c.circle((9.4, y), 0.13, fill=ink, color=ink)
        words(c, 9.65, y, text, pos="right")
