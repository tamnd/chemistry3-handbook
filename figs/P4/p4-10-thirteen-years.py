"""P4, Chapter 10, fig:whl-thirteen. The years from the simple law of iodine to the test with light, and the prize."""

from _p4_10 import BACK, FORWARD, FULL, HIDDEN, card, lines, page

from chb.figlib import figure

EVENTS = ((1899, 1.55, 1, FORWARD, ("Bodenstein:", "iodine has a simple law")), (1907, 3.65, -1, BACK, ("Bodenstein, Lind:", "a law with a brake")),
          (1913, 6.0, 1, HIDDEN, ("Bodenstein:", "chains, for light")), (1919, 8.0, -1, HIDDEN, ("Christiansen:", "the wheel")),
          (1924, 10.2, 1, FORWARD, ("Bodenstein:", "the test with light")), (1956, 12.2, -1, "ink", ("Nobel Prize", "for chains")))


@figure("p4-10-thirteen-years", size=(FULL, 2.35), kind="map",
        alt="A line of years. 1899, Bodenstein: iodine has a simple law. 1907, Bodenstein and Lind: a law with a brake. 1913, Bodenstein: chains, "
            "for light. 1919, Christiansen: the wheel. 1924, Bodenstein: the test with light. After a gap, 1956: the Nobel Prize for chains.")
def years(c):
    page(c, FULL, 2.35)
    y = 2.95
    at = lambda t: 0.9 + 0.362 * (t - 1897) if t < 1950 else 12.55             # noqa: E731
    c.segment((0.3, y), (11.4, y), width=1.2)
    c.segment((11.4, y), (12.0, y), width=1.2, dash="dotted")
    c.arrow((12.0, y), (13.35, y), width=1.2)
    for t, x, up, colour, words in EVENTS:
        q = at(t)
        c.segment((q, y), (q, y + up * 0.75), color=colour, width=0.8)
        c.point((q, y), color=colour, r=2.8)
        c.text((q, y - up * 0.38), str(t), pos="center", tick=True)
        wide = 1.75 if t in (1899, 1924) else 1.4 if t != 1956 else 1.0
        x = min(max(q, wide + 0.05), 13.4 - wide)
        card(c, x - wide, y + (0.75 if up > 0 else -1.95), x + wide, y + (1.95 if up > 0 else -0.75), colour)
        lines(c, x, y + (1.6 if up > 0 else -1.1), *words, step=0.48)
