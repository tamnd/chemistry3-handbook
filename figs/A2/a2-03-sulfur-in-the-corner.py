"""A2, Chapter 3, fig:twp-sulfur. Carbon oxide sulfide: the three bars, and the two small ones under a lens with their parts."""

from _a2_03 import FULL, GREY, MASS, STRUT, balls, figure, group, mass, page, tint


@figure("a2-03-sulfur-in-the-corner", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="On the left three measured bars at 60, 61 and 62 with 100, 1.91 and 4.70. A circle around the two small ones "
            "leads to a picture on a larger scale. There the bar at 61 is a stack of carbon 13 with 1.08, sulfur 33 with 0.79 "
            "and a thin line of oxygen 17. The bar at 62 is a stack of sulfur 34 with 4.47 and oxygen 18 with 0.21.")
def sulfur_in_the_corner(c):
    page(c, FULL, 2.7)
    peaks = group("COS", 60, 61, 62)
    s = mass(c, (0.2, 4.6, 1.35, 5.4), peaks, 59, 63, (60, 61, 62), width=6, mark=False)
    for at, h in peaks:
        s.name(at, h / 100, f"{h:.2f}" if h < 99 else "100", dy=0.28)
    balls(c, "carbonyl-sulfide", 3.4, 4.7, 0.42)
    c.rounded_rect(s.x(60.6), 1.2, s.x(62.5), 2.1, 0.1, color=GREY, width=1.0)
    c.segment((s.x(62.5), 2.1), (5.6, 6.3), color=GREY, width=0.8)
    c.segment((s.x(62.5), 1.2), (5.6, 0.75), color=GREY, width=0.8)
    c.rounded_rect(5.6, 0.75, 13.35, 6.3, 0.12, color=GREY, width=1.0, fill="white")
    y0, up = 1.5, 0.86
    c.segment((6.0, y0), (13.0, y0), color="ink", width=0.8)
    for x, name, parts in ((7.1, "61", (("$^{13}$C", 1.08, tint(MASS, 0.75)), ("$^{33}$S", 0.79, "#F3D34A"), ("$^{17}$O", 0.04, "#D9534F"))),
                           (10.4, "62", (("$^{34}$S", 4.47, "#F3D34A"), ("$^{18}$O", 0.21, "#D9534F")))):
        low = 0.0
        for words, h, fill in parts:
            a, b = y0 + up * low, y0 + up * (low + h)
            c.polygon([(x - 0.5, a), (x + 0.5, a), (x + 0.5, b), (x - 0.5, b)], color="ink", width=0.8, fill=fill)
            c.text((x + 0.65, max((a + b) / 2, b - 0.02 if h < 0.3 else 0) + (0.08 if h < 0.3 else 0)), STRUT + f"{words} {h:.2f}", pos="right", gap=0)
            low += h
        c.text((x, y0 - 0.36), STRUT + name)
