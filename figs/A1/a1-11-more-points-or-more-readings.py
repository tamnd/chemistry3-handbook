"""A1, Chapter 11, fig:cal-more. The bar at 4.60 mg/L against the number of readings, for 6 and for 12 glasses."""

from _a1_11 import ANALYTE, STRUT, TITRANT, back, page, plot, dots

from chb.figlib import FULL, figure

SIX = lambda m: back(4.6, m, 6, 5, 70, 0.0012, 0.05)
TWELVE = lambda m: back(4.6, m, 12, 5, 140, 0.0012, 0.05)
assert [round(SIX(m), 3) for m in (1, 2, 3, 5, 10, None)] == [0.026, 0.020, 0.017, 0.015, 0.012, 0.010]
assert [round(TWELVE(m), 3) for m in (1, 2, 3, 5, 10, None)] == [0.025, 0.018, 0.015, 0.013, 0.010, 0.007]


@figure("a1-11-more-points-or-more-readings", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="The bar in milligrams per litre against 1 to 15 readings of the sample. With 6 glasses in the line it falls from 0.026 and comes down to a dashed floor at 0.010. With 12 glasses it falls from 0.025 "
            "to a floor at 0.007. Most of the way is done after three readings.")
def more(c):
    page(c, FULL, 2.4)
    f = plot(c, (1.3, 1.25, 9.9, 5.0), (0, 15.6), (0, 0.03), range(1, 16, 2), (0, 0.01, 0.02, 0.03), "readings of the sample", "bar, mg/L")
    ms = range(1, 16)
    for fn, ink, words, up in ((SIX, ANALYTE, "6 glasses in the line", 0.42), (TWELVE, TITRANT, "12 glasses in the line", -0.42)):
        f.curve((list(ms), [fn(m) for m in ms]), color=ink, width=1.4)
        dots(f, ms, [fn(m) for m in ms], ink, 0.08)
        c.segment(tuple(f(0, fn(None))), tuple(f(15.6, fn(None))), color=ink, width=1.0, dash="dashed")
        y = f(0, fn(None))[1]
        c.text((10.1, y + (0.62 if up > 0 else -0.1)), STRUT + words, pos="right", color=ink)
        c.text((10.1, y + (0.17 if up > 0 else -0.55)), STRUT + f"floor {fn(None):.3f}", pos="right", color=ink)
