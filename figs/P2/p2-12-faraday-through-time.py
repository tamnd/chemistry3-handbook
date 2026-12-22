"""P2, Chapter 12, fig:cor-faraday-through-time. How well the Faraday constant was known, from 1960 to 2014."""

from _p2_12_push import F

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

# (year, value, uncertainty in C/mol): 1960 from craig1960, page 381; then CODATA (nist2026f)
KNOWN = [(1960, 96490.0, 2.4), (1998, 96485.3415, 0.0039), (2002, 96485.3383, 0.0083), (2006, 96485.3399, 0.0024),
         (2010, 96485.3365, 0.0021), (2014, 96485.33289, 0.00059)]


@figure("p2-12-faraday-through-time", size=(WIDE, 2.8), kind="graph",
        alt="The relative uncertainty of the Faraday constant against the year, on a scale where each step is a factor of "
            "ten. It falls from 25 parts in a million in 1960 to 0.04 in 1998, stays between 0.02 and 0.09 until 2010, and "
            "is 0.006 in 2014. In 2019 a dashed line marks that the value became exact.")
def time(c):
    import math
    ppm = [1e6 * u / v for _, v, u in KNOWN]
    assert [round(p, 3) for p in ppm] == [24.873, 0.04, 0.086, 0.025, 0.022, 0.006]
    assert all(abs(v - F) < 5 for _, v, _ in KNOWN)
    f = ph.Frame(c, (1955, 2025), (-3, 2), box=(0, 0, 8.6, 4.4))
    c.arrow((0, 0), (0, 4.8), width=0.9)
    c.arrow((0, 0), (9.0, 0), width=0.9)
    for k, name in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100")):
        y = f(1955, k)[1]
        c.segment((0, y), (8.6, y), color="muted", width=0.3)
        c.text((-0.2, y), name, pos="left", gap=0, size="footnotesize")
    for y in (1960, 1980, 2000, 2020):
        x = f(y, -3)[0]
        c.segment((x, 0), (x, -0.08), width=0.8)
        c.text((x, -0.32), str(y), size="footnotesize")
    c.text((0, 5.1), "uncertainty in parts per million", pos="right", gap=0)
    pts = [f(y, math.log10(p)) for (y, _, _), p in zip(KNOWN, ppm, strict=True)]
    c.path([tuple(p) for p in pts], color="accent", width=0.8)
    for p in pts:
        c.circle(tuple(p), 0.1, n=24, color=None, fill="accent")
    x = f(2019, 0)[0]
    c.segment((x, 0), (x, 4.4), width=1.0, dash="dashed")
    c.text((x + 0.15, 3.6), "exact", pos="right", gap=0)
    c.text((pts[0][0] + 0.25, pts[0][1]), "silver, 1960", pos="right", gap=0)
