"""S13, Chapter 4, fig:iso-chlorine-pairs. The three kinds of chlorine molecule as parts of a square, and the peaks that they give."""

from _s13 import page
from _s13_04 import HEAVY, ISO, LIGHT, atom
from _s13_lines import Scale

from chb.figlib import FILL, FULL, figure, tint

P = ISO["Cl"][0][2] / 100
PEAKS = ((70, P * P), (72, 2 * P * (1 - P)), (74, (1 - P) ** 2))
assert [f"{100 * s:.1f}" for _, s in PEAKS] == ["57.5", "36.7", "5.9"]


@figure("s13-04-chlorine-pairs", size=(FULL, 2.75), kind="graph",
        alt="On the left a square. Its sides are cut at 76 percent, and so it has four fields: two light atoms, light with heavy, heavy with light, and two "
            "heavy atoms. On the right a mass spectrum with three bars: 57.5 percent at 70, 36.7 at 72 and 5.9 at 74.")
def pairs(c):
    page(c, FULL, 2.75)
    x0, y0, s = 2.2, 0.95, 4.6
    q = s * P
    for a, b, u, v, ink in ((x0, y0, q, q, LIGHT), (x0 + q, y0, s - q, q, "#6B7280"), (x0, y0 + q, q, s - q, "#6B7280"), (x0 + q, y0 + q, s - q, s - q, HEAVY)):
        c.path([(a, b), (a + u, b), (a + u, b + v), (a, b + v)], closed=True, color=None, fill=tint(ink, 0.78), layer=FILL)
        two = (ink == HEAVY or (ink != LIGHT and a > x0), ink == HEAVY or (ink != LIGHT and b > y0))
        r = 0.29 if ink == LIGHT else 0.24
        if two[0] and not two[1]:
            at = ((a + u / 2, b + v / 2 + r), (a + u / 2, b + v / 2 - r))
        else:
            at = ((a + u / 2 - r, b + v / 2), (a + u / 2 + r, b + v / 2))
        for p, h in zip(at, two, strict=True):
            atom(c, *p, r, HEAVY if h else LIGHT, 37 if h else 35)
    c.path([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], closed=True, color="ink", width=0.9)
    c.segment((x0 + q, y0), (x0 + q, y0 + s), color="ink", width=0.7)
    c.segment((x0, y0 + q), (x0 + s, y0 + q), color="ink", width=0.7)
    c.text((x0 + s / 2, 0.15), "the first atom", pos="center")
    c.text((0.75, y0 + s / 2 + 0.25), "the second", pos="center")
    c.text((0.75, y0 + s / 2 - 0.25), "atom", pos="center")
    c.text((x0 + q / 2, y0), "76 percent", pos="below", size="footnotesize")
    c.text((x0 + (q + s) / 2, y0), "24", pos="below", size="footnotesize")
    c.text((x0, y0 + q / 2), "76", pos="left", size="footnotesize")
    c.text((x0, y0 + (q + s) / 2), "24", pos="left", size="footnotesize")
    m = Scale(c, (8.0, 1.5, 13.0, 5.2), 69, 75)
    for (v, share), ink in zip(PEAKS, (LIGHT, "#6B7280", HEAVY), strict=True):
        m.bar(v, 100 * share, w=0.6, full=60, label=f"{100 * share:.1f}", fill=ink)
    m.axis((70, 72, 74), "mass of a pair", "u")
    c.text((8.0, 5.95), "share of the pairs, percent", pos="right", gap=0)
