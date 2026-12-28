"""B2, Chapter 14, first days."""

from _b2_14 import dot, graph, page, tint, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-14-first-days", size=(FULL, H), kind="graph",
        alt="Left, three bars: 41, 71 and 92 percent of the glucose is newly built after 12, 20 and 40 hours. Right, two lines from the start to the end of six days: glucose falls from 5.4 to 3.8 mmol/L, and 3-hydroxybutyrate rises from 0.07 to 4.0 mmol/L.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 48), (0, 100), (1.0, 1.3, 6.0, 6.0), (0, 12, 24, 36, 48), (0, 25, 50, 75, 100), "hours without food", r"newly built glucose, \%", down=0.85)
    for t, v in ((12, 41), (20, 71), (40, 92)):
        (x, y0), (_, y1) = f(t, 0), f(t, v)
        c.polygon([(x - 0.3, y0), (x + 0.3, y0), (x + 0.3, y1), (x - 0.3, y1)], fill=tint("#15803D", 0.45), color="#15803D", width=1.0)
        words(c, x, y1 + 0.27, str(v), "#15803D")
    f = graph(c, (0, 6), (0, 6), (7.7, 1.3, 12.9, 6.0), (0, 6), (0, 2, 4, 6), "days without food", "mmol/L in the blood", down=0.85)
    for a, b, ink in ((5.4, 3.8, "#A16207"), (0.07, 4.0, "#BE123C")):
        c.segment(f(0, a), f(6, b), color=ink, width=2.0, dash="dashed")
        for p in (f(0, a), f(6, b)):
            dot(c, p, ink, 0.13)
    words(c, *f(2.3, 5.4), "glucose", "#A16207")
    words(c, *f(3.0, 0.75), "3-hydroxybutyrate", "#BE123C")
