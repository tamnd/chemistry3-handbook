"""P4, Chapter 3, fig:hon-check-end. An early stop and a late one, with the curves of three ends."""

from _p4_03 import BACK, FORWARD, FULL, HIDDEN, fit, frame, gone, np, page, rings

from chb.figlib import figure

SHORT = (np.arange(1, 13.0), np.array([3.2, 5.7, 8.4, 10.0, 13.9, 15.7, 17.0, 19.2, 20.6, 21.8, 23.8, 24.6]))          # invented
LONG = (np.arange(5, 61, 5.0), np.array([13.3, 21.8, 27.8, 30.9, 35.3, 36.8, 37.4, 38.7, 39.0, 39.0, 39.9, 39.5]))     # invented


@figure("p4-03-check-end", size=(FULL, 2.3), kind="graph",
        alt="Two plots with twelve rings each and three curves with the ends 34, 40 and 50. Left, stopped after 12 minutes: all three curves run through "
            "the rings. Right, followed for 60 minutes: only the curve with the end 40 runs through the rings.")
def two(c):
    page(c, FULL, 2.3)
    for i, (t, x) in enumerate((SHORT, LONG)):
        x0, top = 0.95 + 6.7 * i, 13 if i == 0 else 65
        f = frame(c, (0, top), (0, 52), (x0, 0.95, x0 + 4.7, 5.2))
        f.axes("t", "x", "min" if i else "", "", xticks=(0, 5, 10) if i == 0 else (0, 20, 40, 60), yticks=(0, 20, 40), over=0.2)
        for e, colour in ((34, BACK), (40, FORWARD), (50, HIDDEN)):
            b = fit(gone, t, x, (e, 40, 0.08), hold=(0,)).b
            f.curve(lambda s, b=b: float(gone(s, *b)), next(t for t in np.linspace(0.3, 9, 88) if gone(t, *b) > 0), top, color=colour, width=0.9)
            if i:
                c.label(f(65, float(gone(65, *b))), str(e), pos="right", gap=4, color=colour)
        rings(c, f, t, x, color="ink", r=1.7)
