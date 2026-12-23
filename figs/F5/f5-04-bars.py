"""F5, Chapter 4, Section 4: one little line with three meanings."""

from _f5_04 import BAD, CHOSEN, FINE, GOOD, LOST, PAPER, RAW, STRUT, TEN, Axes, card, cross, lines, marks, math, mean, num, page, side, spread, tick

from chb.figlib import FULL, figure

T9, T15, T18 = 2.262, 2.131, 2.101                          # the factors for 95 percent with 9, 15 and 18 degrees of freedom


def three(values, t):
    """Standard deviation, standard uncertainty of the mean, half of the interval for 95 percent."""
    s = spread(values)
    u = s / math.sqrt(len(values))
    return s, u, t * u


assert [round(v, 2) for v in three(TEN, T9)] == [2.0, 0.63, 1.43]


@figure("f5-04-one-bar-three-meanings", size=(FULL, 2.3), kind="graph",
        alt="Ten invented readings from 7 to 13 with the mean 10. Beside them stand three points at 10 with lines of different length: plus and minus 2.0 for the spread of the readings, 0.63 for the uncertainty of the mean, and 1.4 for the interval of 95 percent.")
def one_bar(c):
    page(c, FULL, 2.3)
    a = Axes(c, (1.0, 1.3, 12.7, 5.0), (0, 4), (6, 14), (), marks((6, 8, 10, 12, 14)), "", "reading in mg")
    for v, s in zip(TEN, side(TEN)):
        a.dot(0.5 + 0.075 * s, v, open_=True, r=0.09)
    words = (("the ten readings", "invented"), ("standard", "deviation"), ("uncertainty", "of the mean"), ("interval for", "95 percent"))
    for k, w in enumerate(words):
        lines(c, a(k + 0.5, 6)[0], 0.93, w, size=FINE, step=0.4, pos="center")
    for k, half in enumerate(three(TEN, T9)):
        a.whisker(k + 1.5, 10 - half, 10 + half)
        a.dot(k + 1.5, 10, r=0.09)
        p = a(k + 1.5, 10)
        c.text((p[0] + 0.25, p[1]), rf"\strut $\pm\,{half:.2g}$" if k else r"\strut $\pm\,2.0$", pos="right", gap=0, size=FINE)


@figure("f5-04-bar-with-words", size=(FULL, 2.0), kind="drawing",
        alt="One point with a line, and two captions. The first says: mean with error bar. It is marked as wrong. The second says: mean of 10 readings, the line is plus and minus one standard uncertainty of the mean. It is marked as right.")
def with_words(c):
    page(c, FULL, 2.0)
    for x0, head, words, good in ((0.2, "says nothing", ["Mean with error bar."], 0), (6.75, "can be read", ["Mean of 10 readings.", r"The line is $\pm$ one standard", "uncertainty of the mean."], 1)):
        card(c, x0, 0.25, x0 + 6.25, 4.8, fill=PAPER)
        x = x0 + 1.0
        c.segment((x, 1.3), (x, 3.6), width=1.4)
        for y in (1.3, 3.6):
            c.segment((x - 0.2, y), (x + 0.2, y), width=1.4)
        c.circle((x, 2.45), 0.11, color=CHOSEN, fill=CHOSEN)
        lines(c, x0 + 1.75, 2.45 + 0.23 * (len(words) - 1), words, size=FINE)
        (tick if good else cross)(c, x0 + 0.95, 4.3)
        c.text((x0 + 1.35, 4.3), STRUT + head, pos="right", gap=0, color=GOOD if good else BAD)


@figure("f5-04-more-readings-shorter-bar", size=(FULL, 2.3), kind="graph",
        alt="Means of 4, 10, 40 and 160 readings with the standard deviation 2.0. The light line for the spread stays at plus and minus 2.0. The dark line for the uncertainty of the mean gets shorter: 1.0, 0.63, 0.32 and 0.16.")
def more(c):
    page(c, FULL, 2.3)
    a = Axes(c, (1.2, 1.25, 12.6, 4.9), (0, 4), (7, 13), (), marks((8, 10, 12)), "", "reading in mg")
    c.text((1.3, 0.85), STRUT + "readings", pos="left", gap=0, size=FINE)
    for k, n in enumerate((4, 10, 40, 160)):
        u = 2 / math.sqrt(n)
        a.whisker(k + 0.42, 8, 12, color=RAW)
        a.dot(k + 0.42, 10, r=0.08, color=RAW)
        a.whisker(k + 0.58, 10 - u, 10 + u, color=CHOSEN, width=2.2)
        a.dot(k + 0.58, 10, r=0.08)
        c.text((a(k + 0.5, 7)[0], 0.85), STRUT + str(n), size=FINE)
        p = a(k + 0.58, 10)
        c.text((p[0] + 0.25, p[1]), rf"\strut $\pm\,{u:.2g}$" if k else r"\strut $\pm\,1.0$", pos="right", gap=0, size=FINE, color=CHOSEN)
    c.text((6.9, 0.4), STRUT + "grey: standard deviation, blue: uncertainty of the mean", size=FINE)


@figure("f5-04-overlap-is-no-test", size=(FULL, 2.4), kind="graph",
        alt="Two pairs of means of ten readings each. On the left the lines are intervals of 95 percent, they overlap, and still the difference of 2.2 with plus and minus 1.9 does not hold zero. On the right the lines are uncertainties of the mean, there is a gap between them, and the difference of 1.5 with plus and minus 1.9 holds zero.")
def overlap(c):
    page(c, FULL, 2.4)
    s, u, half = three(TEN, T9)
    wide = T18 * u * math.sqrt(2)
    assert round(wide, 1) == 1.9 and 2.2 < 2 * half and 1.5 > 2 * u and 1.5 < wide < 2.2
    for x0, d, h, head, foot, colour in ((0.9, 2.2, half, "intervals for 95 percent", "a clear difference", GOOD), (7.6, 1.5, u, "uncertainties of the mean", "no clear difference", LOST)):
        a = Axes(c, (x0, 1.2, x0 + 2.4, 4.5), (0, 2), (8, 14), (), marks((8, 10, 12, 14)), "", "mean in mg")
        for k, m in enumerate((10, 10 + d)):
            a.whisker(k + 0.5, m - h, m + h)
            a.dot(k + 0.5, m, r=0.08)
        for y in ((10 + h, 10 + d - h)):
            c.segment(a(0.3, y), a(1.7, y), color=RAW, width=0.7, dash="dashed")
        b = Axes(c, (x0 + 3.5, 1.2, x0 + 4.9, 4.5), (0, 1), (-2, 5), (), marks((-2, 0, 2, 4)), "", "difference")
        c.segment(b(0, 0), b(1, 0), color=RAW, width=0.9, dash="dashed")
        b.whisker(0.5, d - wide, d + wide, color=colour, width=1.8)
        b.dot(0.5, d, r=0.08, color=colour)
        c.text((x0 + 2.4, 5.6), STRUT + head, size=FINE)
        c.text((x0 + 2.4, 0.65), STRUT + foot, color=colour)


SIXTEEN = (6.3, 7.3, 8.0, 8.4, 8.8, 9.1, 9.5, 9.8, 10.2, 10.5, 10.9, 11.2, 11.6, 12.0, 12.7, 13.7)


@figure("f5-04-check-bars", size=(FULL, 2.1), kind="graph",
        alt="Sixteen invented readings from 6.3 to 13.7 with the mean 10. Beside them stands their mean with a line that goes from 9.5 to 10.5 and has no words.")
def check_bars(c):
    page(c, FULL, 2.1)
    s, u, half = three(SIXTEEN, T15)
    assert mean(SIXTEEN) == 10 and (f"{s:.1f}", f"{u:.1f}", f"{half:.1f}") == ("2.0", "0.5", "1.1"), (mean(SIXTEEN), s)
    a = Axes(c, (2.6, 0.9, 9.4, 4.55), (0, 2), (6, 14), (), marks((6, 8, 10, 12, 14)), "", "reading in mg")
    for k, v in enumerate(SIXTEEN):
        a.dot(0.5 + 0.1 * ((k * 2) % 5 - 2), v, open_=True, r=0.08)
    a.whisker(1.5, 10 - u, 10 + u)
    a.dot(1.5, 10, r=0.09)
    c.text((a(0.5, 6)[0], 0.5), STRUT + "16 readings, invented", size=FINE)
    c.text((a(1.5, 6)[0], 0.5), STRUT + "the mean", size=FINE)
    c.text((a(1.5, 10)[0] + 0.35, a(1.5, 10)[1]), STRUT + "what is this line?", size=FINE, pos="right", gap=0, color=LOST)
