"""A1, Chapter 11, fig:cal-soup-dims. The signal of the soup is taken to the line of the water."""

from _a1_11 import ANALYTE, SOUP, STRUT, WATER, page, plot

from chb.figlib import FULL, figure

assert round(2.0 * 0.040 / 0.050, 2) == 1.60


@figure("a1-11-soup-dims-the-light", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two lines from zero. The grey line of the water climbs by 0.050 for each milligram per litre, the red line of the soup by 0.040. The soup holds 2.0 and gives 0.080. At this height the grey line stands over "
            "1.60. Between 1.60 and 2.00 a red bar marks the missing 0.40.")
def soup(c):
    page(c, FULL, 2.7)
    f = plot(c, (1.3, 1.45, 12.2, 6.0), (0, 3.2), (0, 0.16), (0, 1, 2, 3), (0, 0.04, 0.08, 0.12, 0.16), "mg/L of dye", "signal")
    f.curve(lambda t: 0.05 * t, 0, 3.15, color=WATER, width=2.2)
    f.curve(lambda t: 0.04 * t, 0, 3.15, color=SOUP, width=2.2)
    c.arrow(tuple(f(2, 0)), tuple(f(2, 0.0785)), color=SOUP, width=1.4)
    c.arrow(tuple(f(2, 0.08)), tuple(f(1.615, 0.08)), color=ANALYTE, width=1.4)
    c.arrow(tuple(f(1.6, 0.08)), tuple(f(1.6, 0.002)), color=ANALYTE, width=1.4)
    c.text(tuple(f(3.15, 0.152) + (-1.5, 0.05)), STRUT + "in water", pos="left", color=WATER)
    c.text(tuple(f(3.18, 0.097)), STRUT + "in the soup", pos="left", color=SOUP)
    c.text(tuple(f(2.05, 0.02)), STRUT + "in it: 2.00", pos="right", color=SOUP)
    c.text(tuple(f(1.55, 0.02)), STRUT + "found: 1.60", pos="left", color=ANALYTE)
    c.text(tuple(f(2.07, 0.075)), "0.080", pos="right", color=SOUP)
