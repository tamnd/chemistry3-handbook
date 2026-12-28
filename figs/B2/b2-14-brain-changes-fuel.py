"""B2, Chapter 14, brain changes fuel."""

from _b2_14 import CARBON, GREY, graph, page, tint, words

from chb.figlib import FULL, figure

H = 2.6


@figure("b2-14-brain-changes-fuel", size=(FULL, H), kind="graph",
        alt="Three pairs of bars, grams in 12 hours. At the start 61 of glucose and 2 of ketone bodies. After 3 days 41 and 21. After 6 weeks, in another study, 21.5 and 18.5.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 3), (0, 70), (1.2, 1.35, 10.0, 5.9), (), (0, 20, 40, 60), "", "taken up by the brain in 12 h, g", grid=True)
    for k, (t, a, b) in enumerate((("at the start", 61, 2), ("after 3 days", 41, 21), ("after 6 weeks", 21.5, 18.5))):
        for s, v, ink in ((-1, a, "#D97706"), (1, b, CARBON)):
            (x, y0), (_, y1) = f(k + 0.5, 0), f(k + 0.5, v)
            x += 0.5 * s
            c.polygon([(x - 0.42, y0), (x + 0.42, y0), (x + 0.42, y1), (x - 0.42, y1)], fill=tint(ink, 0.35), color=ink, width=1.0)
            words(c, x, y1 + 0.27, f"{v:g}", ink)
        words(c, f(k + 0.5, 0)[0], 0.95, t)
        if k == 2:
            words(c, f(k + 0.5, 0)[0], 0.5, "(another study)", GREY)
    for y, t, ink in ((5.0, "glucose", "#D97706"), (4.4, "ketone bodies", CARBON)):
        c.polygon([(10.4, y - 0.16), (10.8, y - 0.16), (10.8, y + 0.16), (10.4, y + 0.16)], fill=tint(ink, 0.35), color=ink, width=1.0)
        words(c, 10.95, y, t, pos="right")
