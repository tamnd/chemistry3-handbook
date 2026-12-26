"""P5, Chapter 6, fig:nmd-forecast-line. Nine forecasts against nine findings, and by how many percent each is off."""

from _p5 import SHAKE, page
from _p5_06 import FOUND, water

from chb.figlib import figure

POINTS = [(kind, told, found) for kind in ("H2O", "D2O", "HDO") for (told, _), found in zip(water(kind), FOUND[kind], strict=True)]


def spot(c, x, y, kind):
    if kind == "H2O":
        c.circle((x, y), 0.09, color="ink", width=1.0, fill="ink", layer=3)
    elif kind == "D2O":
        c.polygon([(x - 0.1, y - 0.1), (x + 0.1, y - 0.1), (x + 0.1, y + 0.1), (x - 0.1, y + 0.1)], color=SHAKE, fill=SHAKE, width=0.5)
    else:
        c.polygon([(x - 0.12, y - 0.09), (x + 0.12, y - 0.09), (x, y + 0.13)], color="#7E22CE", fill="#7E22CE", width=0.5)


@figure("p5-06-forecast-against-finding", size=(5.3, 2.8), kind="graph",
        alt="Left, the measured place against the computed place for nine lines between 1100 and 3800. All points lie nearly on the line of equal values. Right, how many percent each computed place is off: zero for the three lines of light water, between minus 1.4 and minus 0.9 for heavy water, and minus 0.5, minus 1.1 and zero for half heavy water.")
def points(c):
    page(c, 5.3, 2.8)
    x0, y0, s = 1.5, 1.35, 5.2 / 3000
    f = lambda p, o: o + (p - 1000) * s
    c.segment((x0, y0), (x0 + 5.2, y0), width=0.8)
    c.segment((x0, y0), (x0, y0 + 5.2), width=0.8)
    for t in (1000, 2000, 3000, 4000):
        c.segment((f(t, x0), y0), (f(t, x0), y0 - 0.1), width=0.8)
        c.segment((x0, f(t, y0)), (x0 - 0.1, f(t, y0)), width=0.8)
        c.text((f(t, x0), y0 - 0.12), rf"\strut {t}", pos="below", size="small", gap=0)
        c.text((x0 - 0.14, f(t, y0)), rf"\strut {t}", pos="left", size="small", gap=0)
    c.segment((f(1000, x0), f(1000, y0)), (f(4000, x0), f(4000, y0)), color="light", width=1.0)
    for kind, told, found in POINTS:
        spot(c, f(told, x0), f(found, y0), kind)
    c.text((x0 + 2.6, 0.75), r"\strut computed place in cm$^{-1}$", pos="below", size="small", gap=0)
    c.text((x0 + 0.15, 6.45), r"\strut measured place in cm$^{-1}$", pos="right", size="small", gap=0)
    for k, (kind, words) in enumerate((("H2O", "H$_2$O"), ("D2O", "D$_2$O"), ("HDO", "HDO"))):
        spot(c, x0 + 3.55, 3.1 - 0.5 * k, kind)
        c.text((x0 + 3.8, 3.1 - 0.5 * k), r"\strut " + words, pos="right", size="small", gap=0)
    u0, u1, top = 8.9, 12.9, 5.3
    g = lambda p: u0 + (u1 - u0) * (p - 1000) / 3000
    h = lambda o: top + 1.9 * o
    c.segment((u0, top), (u1, top), color="ink", width=0.8)
    c.segment((u0, h(-1.7)), (u0, h(0.3)), width=0.8)
    for t in (0, -1):
        c.segment((u0, h(t)), (u0 - 0.1, h(t)), width=0.8)
        c.text((u0 - 0.14, h(t)), r"\strut " + ("0" if t == 0 else "$-$1") + r" \%", pos="left", size="small", gap=0)
    c.segment((u0, h(-1)), (u1, h(-1)), color="light", width=0.7)
    for kind, told, found in POINTS:
        spot(c, g(found), h(100 * (told / found - 1)), kind)
    c.text((u0 + 2.0, 6.25), r"\strut error of the computed place", size="small")
    for t in (1000, 4000):
        c.text((g(t), h(-1.7) - 0.05), rf"\strut {t}", pos="below", size="small", gap=0)
    c.segment((u0, h(-1.7)), (u1, h(-1.7)), width=0.8)
