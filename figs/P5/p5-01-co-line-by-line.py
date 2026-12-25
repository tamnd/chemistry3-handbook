"""P5, Chapter 1, fig:wlt-co-line-by-line. The measured comb of carbon monoxide: one strip of the pen, and all 48 lines."""

from _p5_01 import FULL, SHAKE, Frame, base, co_comb, co_lines, figure, page, pen, record, say

H = 3.35


@figure("p5-01-co-line-by-line", size=(FULL, H), kind="graph",
        alt="Above, the traced curve of the pen between 2113 and 2184 waves for each centimetre: large teeth about 4 apart, a missing one near 2143, and small teeth between them. Below, on a wider axis from 2010 to 2250, the 48 measured places as orange marks and nine calculated ones as shorter grey marks, with the same missing tooth.")
def draw(c):
    page(c, FULL, H)
    trace = record("co", 2)
    f = Frame(c, (2112, 2185), (0, 1), (0.3, 3.55, 13.1, 7.8))
    pen(c, trace, lambda k: f(k, 0)[0], 3.75, 7.8)
    base(c, f, "", range(2120, 2181, 10), over=0.25)
    say(c, 0.3, 8.2, "the pen of 1960, one strip of four", color="mutedtext")
    g = Frame(c, (2010, 2250), (0, 1), (0.3, 1.25, 13.1, 1.95))
    seen = dict(co_lines())
    for name, place, _ in co_comb():
        if name not in seen:
            c.segment(g(place, 0), g(place, 0.6), color="muted", width=1.2)
    for place in seen.values():
        c.segment(g(place, 0), g(place, 1), color=SHAKE, width=1.2)
    base(c, g, "wavenumber, cm⁻¹", range(2020, 2241, 40), over=0.25)
    for a, b in ((2112, 0.3), (2185, 13.1)):
        c.segment(g(a, 1.05), (b, 3.0), color="muted", width=0.6, dash="dashed")
    say(c, 0.3, 0.35, "48 lines of the table, measured", color=SHAKE)
    say(c, 5.9, 0.35, "nine more, calculated", color="mutedtext")
    say(c, *g(2143.3, 1.45), "no tooth here", pos="center")
