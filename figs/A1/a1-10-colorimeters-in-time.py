"""A1, Chapter 10, fig:bee-in-time. Five ways to read a colour, and the years that we know."""

from _a1_10 import ANALYTE, BLUE, EDGE, STRUT, W, cell, glass, halves, page, seen, tint, wave

from chb.figlib import FULL, figure

COLOURS = "real"
X = [1.35 + 2.69 * k for k in range(5)]
WORDS = (("a row of", "known glasses"), ("two depths,", "one eye"), ("a filter, a cell", "and a current"), ("a prism", "and a slit"), ("all colours", "at once"))
WHEN = ("", "year open", "1930s, 1940s", "", "")
Y = 4.6
A, B, T0, T1 = 0.7, 12.8, 1720, 1950
at = lambda year: A + (B - A) * (year - T0) / (T1 - T0)


def lamp(c, x, y):
    c.circle((x, y), 0.17, fill="#F7D154", color=EDGE, width=0.7)


@figure("a1-10-colorimeters-in-time", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Five small pictures in a row: a row of known glasses, two depths with one eye, a filter with a light-sensitive cell and a current, a prism with a slit, and all colours at "
            "once. Below, a line of years with the law in 1729, 1760 and 1852, and a bar for the first cells with a current in the 1930s and 1940s.")
def in_time(c):
    page(c, FULL, 3.0)
    for k in range(4):                                                          # a row of glasses from pale to dark
        glass(c, X[0] - 0.84 + 0.56 * k, Y - 0.7, 0.36, 1.25, 1.0, seen(BLUE, 20, 0.25 * (k + 1)), wall=0.04)
    for dx, mm in ((-0.42, 1.1), (0.42, 0.65)):                                 # two depths and one round field
        glass(c, X[1] + dx, Y - 0.95, 0.55, 1.25, mm, seen(BLUE, 20, 0.7 / mm), wall=0.04)
    halves(c, X[1], Y + 0.95, 0.38, seen(BLUE, 15), seen(BLUE, 15))
    lamp(c, X[2] - 1.0, Y)                                                      # filter, cell, detector with a needle
    c.segment((X[2] - 0.83, Y), (X[2] + 0.45, Y), color="#D62F1F", width=1.6)
    c.polygon([(X[2] - 0.68, Y - 0.5), (X[2] - 0.55, Y - 0.5), (X[2] - 0.55, Y + 0.5), (X[2] - 0.68, Y + 0.5)], fill="#D62F1F", color=EDGE, width=0.6)
    cell(c, X[2] - 0.35, Y - 0.6, 0.5, 1.2, seen(BLUE, 14))
    c.circle((X[2] + 0.82, Y), 0.38, fill="#FFFFFF", color=EDGE, width=1.0)
    c.segment((X[2] + 0.82, Y - 0.2), (X[2] + 1.0, Y + 0.22), color="ink", width=1.2)
    lamp(c, X[3] - 1.05, Y + 0.3)                                               # prism, fan, slit
    c.segment((X[3] - 0.9, Y + 0.25), (X[3] - 0.42, Y + 0.05), color="#C08A00", width=1.6)
    c.polygon([(X[3] - 0.75, Y - 0.4), (X[3] + 0.05, Y - 0.4), (X[3] - 0.35, Y + 0.45)], fill="#E6EEF5", color=EDGE, width=0.9)
    for j, nm in enumerate((640, 600, 575, 530, 480, 440)):
        c.segment((X[3] - 0.15, Y - 0.02), (X[3] + 0.72, Y + 0.5 - 0.22 * j), color=wave(nm), width=1.6)
    for a, b in ((-0.95, -0.2), (0.0, 0.8)):
        c.segment((X[3] + 0.78, Y + a), (X[3] + 0.78, Y + b), color="ink", width=2.4)
    c.segment((X[3] + 0.78, Y - 0.1), (X[3] + 1.12, Y - 0.1), color=wave(530), width=1.6)
    for j in range(12):                                                         # a row of small detectors, one for each colour
        x, high = X[4] - 0.96 + 0.16 * j, (1.2, 1.1, 1.15, 1.2, 1.2, 1.1, 0.9, 0.6, 0.35, 0.25, 0.5, 1.0)[j]
        c.polygon([(x, Y - 0.7), (x + 0.13, Y - 0.7), (x + 0.13, Y - 0.7 + high), (x, Y - 0.7 + high)], fill=wave(420 + 24 * j), color=None)
    c.segment((X[4] - 1.0, Y - 0.72), (X[4] + 1.0, Y - 0.72), color=EDGE, width=1.0)
    for x, words, when in zip(X, WORDS, WHEN, strict=True):
        for j, line in enumerate(words):
            c.text((x, 3.0 - 0.42 * j), STRUT + line)
        c.text((x, 2.02), STRUT + when, color="mutedtext")
    for k in range(4):
        c.arrow((X[k] + 1.14, 6.7), (X[k + 1] - 1.14, 6.7), color="muted", width=0.8)
    c.segment((A - 0.3, 0.95), (B + 0.3, 0.95), color="ink", width=1.0)
    c.polygon([(at(1930), 0.85), (at(1950), 0.85), (at(1950), 1.05), (at(1930), 1.05)], fill=tint("#D62F1F", 0.7), color=None)
    for year in (1729, 1760, 1852):
        c.circle((at(year), 0.95), 0.1, fill=ANALYTE, color=None)
        c.text((at(year), 0.45), STRUT + str(year), color=ANALYTE)
    c.text((at(1800), 1.32), STRUT + "the law", color=ANALYTE)
    c.text((at(1940), 0.45), STRUT + "1930 to 1950", color="#A32015")
    c.text((at(1940) + 0.3, 1.38), STRUT + "a current", color="#A32015")
