"""F3, Chapter 13, fig:con-constants-by-year. The Avogadro constant in six tables, before it was fixed."""

from _f3_13 import FIXED, READ
from _f3_13c import BY_YEAR, GONE

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph


@figure("f3-13-constants-by-year", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="Six points with bars, by year, as distances from the number that was fixed later. 1998: 204 above, bar 78. 2002: 123 above, bar 166. "
            "2006: 171 above, bar 50. 2010: 88 above, bar 45. 2014: 16 above, bar 12. 2017: 0, bar 10. A line at zero is the fixed number.")
def constants_by_year(c):
    f = ph.Frame(c, (1995.5, 2020), (-70, 310))
    c.path([f(1995.5, 300), f(1995.5, -70), f(2020, -70)], width=0.5)
    for y in (0, 100, 200, 300):
        c.path([f(1995.5, y), f(2020, y)], color="light", width=0.4, layer=BACK)
        c.label(f(1995.5, y), str(y), pos="left", size="footnotesize", tick=True)
    c.path([f(1995.5, 0), f(2020, 0)], color=FIXED, width=1.1)
    c.text(f(1995.7, 22), "fixed since 2019", pos="right", gap=0, color=FIXED)
    for (year, _, _), (d, u) in zip(BY_YEAR, GONE, strict=True):
        c.segment(f(year, d - u), f(year, d + u), color=READ, width=1.7)
        for e in (d - u, d + u):
            c.segment(f(year - 0.22, e), f(year + 0.22, e), color=READ, width=0.9)
        c.point(f(year, d), color=READ, r=2.2)
        c.text(f(year, -100), str(year), pos="center", size="footnotesize")
    c.text(f(1995.5, 335), "parts in a thousand million above the fixed number", pos="right", gap=0)
