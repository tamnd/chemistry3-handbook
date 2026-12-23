"""Q1, Chapter 4, fig:vib-warm-the-molecules. The shares of the levels of CO at four temperatures."""

from _q1_04 import FULL, INK, SQUARE, frame, page, shares, text

from chb.figlib import figure

H = 3.3
KELVIN = (10, 100, 298.15, 1000)
HILLS = [max(range(80), key=shares("CO", t).__getitem__) for t in KELVIN]
assert HILLS == [1, 4, 7, 13]


@figure("q1-04-warm-the-molecules", size=(FULL, H), kind="graph",
        alt="Four bar graphs of the share of each level J from 0 to 35. At 10 kelvin only the levels 0 to 4 have molecules, with the hill at 1. At 100 kelvin the hill is at 4, at 298 kelvin at 7, and at 1,000 kelvin at 13, low and "
            "wide.")
def four(c):
    page(c, FULL, H)
    for i, (t, hill) in enumerate(zip(KELVIN, HILLS)):
        x0, y0 = 0.95 + 6.6 * (i % 2), 4.95 - 4.1 * (i // 2)
        f = frame(c, (-0.8, 35.8), (0, 52 if t == 10 else 17.3 if t == 100 else 10.4), (x0, y0, x0 + 5.0, y0 + 2.5))
        f.axes("J", r"\mathrm{share}", "", r"\%", xticks=(0, 10, 20, 30), yticks=(0, 25, 50) if t == 10 else (0, 8, 16) if t == 100 else (0, 5, 10), over=(0.05, 0.25))
        for j, s in enumerate(shares("CO", t)[:36]):
            x = f(j, 0)[0]
            if 100 * s > 0.02:
                c.segment((x, f(0, 0)[1]), (x, f(0, 100 * s)[1]), color=INK if j == hill else SQUARE, width=2.0)
        text(c, x0 + 4.9, y0 + 2.0, f"{t:,.0f} K", INK, "left", gap=0)
        text(c, x0 + 4.9, y0 + 1.45, f"hill: $J = {hill}$", INK, "left", gap=0)
