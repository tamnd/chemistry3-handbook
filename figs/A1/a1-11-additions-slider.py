"""A1, Chapter 11, fig:cal-additions-slider. Three soups with one amount of dye: three slopes and one crossing."""

from _a1_11 import ANALYTE, INDICATOR, SOUP, STRUT, TITRANT, page, plot, dots

from chb.figlib import FULL, figure

SOUPS = ((0.045, ANALYTE, "dims by a tenth"), (0.030, SOUP, "dims by two fifths"), (0.015, INDICATOR, "dims by seven tenths"))
assert [round(1 - k / 0.05, 1) for k, *_ in SOUPS] == [0.1, 0.4, 0.7]


@figure("a1-11-additions-slider", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Three lines with the slopes 0.045, 0.030 and 0.015 through points at the additions 0 to 4. The more a soup dims the signal, the flatter its line. To the left all three lines meet the axis at one point, -2.0.")
def three(c):
    page(c, FULL, 2.45)
    f = plot(c, (0.6, 1.2, 9.6, 5.5), (-3, 4.4), (0, 0.29), range(-3, 5), (0, 0.1, 0.2), "added, mg/L", "", yl=("",) * 3)
    c.segment(tuple(f(0, 0)), tuple(f(0, 0.295)), color="ink", width=1.0)
    c.text(tuple(f(0, 0.31)), STRUT + "signal", color="mutedtext")
    for k, ink, words in SOUPS:
        f.curve(lambda t, k=k: k * (2 + t), 0, 4.2, color=ink, width=2.1)
        f.curve(lambda t, k=k: k * (2 + t), -2, 0, color=ink, width=1.6, dash="dashed")
        dots(f, range(5), [k * (2 + t) for t in range(5)], ink, 0.085)
        c.text(tuple(f(4.3, k * 6.3) + (0.15, 0)), STRUT + words, pos="right", color=ink)
    c.circle(tuple(f(-2, 0)), 0.14, n=20, fill="white", color=TITRANT, width=1.9)
    c.text(tuple(f(-2, 0.03) + (-0.1, 0)), "$-2.0$", pos="left", color=TITRANT)
