"""F3, Chapter 13, fig:con-how-far-off. The distance of each of the seven values from their mean, in its own uncertainty."""

from _f3_13 import FIXED, READ, SEVEN, SEVEN_Z, tint

from chb.figlib import BACK, FULL, figure

FAR = [n[0] for n, z in zip(SEVEN, SEVEN_Z, strict=True) if abs(z) > 2]
assert FAR == ["balls of 2017", "USA, older balance", "USA, newer balance"]


@figure("f3-13-how-far-off", size=(FULL, 2.3), kind="graph",
        alt="Seven bars from a middle line. Their lengths are 0.1, 0.6, minus 3.2, 2.1, 2.5, 0.4 and minus 0.7 uncertainties. A grey strip "
            "goes from minus 1 to plus 1. Three bars leave even the range from minus 2 to plus 2.")
def how_far_off(c):
    x0, u, top = 8.6, 1.15, 4.75
    c.polygon([(x0 - u, 0), (x0 + u, 0), (x0 + u, top), (x0 - u, top)], fill=tint("#475569", 0.85), color="none", width=0, layer=BACK)
    for t in range(-3, 4):
        c.path([(x0 + u * t, 0), (x0 + u * t, top)], color="light", width=0.4)
        c.label((x0 + u * t, 0), f"{t:+d}" if t else "0", pos="below", size="footnotesize", tick=True)
    c.segment((x0 - 3.6 * u, 0), (x0 + 3.6 * u, 0), width=0.8)
    for i, ((name, _, _, _), z) in enumerate(zip(SEVEN, SEVEN_Z, strict=True)):
        y, colour = 4.4 - 0.65 * i, FIXED if abs(z) > 2 else READ
        c.text((0, y), name, pos="right", gap=0)
        c.polygon([(x0, y - 0.18), (x0 + u * z, y - 0.18), (x0 + u * z, y + 0.18), (x0, y + 0.18)], fill=tint(colour, 0.35), color=colour, width=0.8)
    c.segment((x0, 0), (x0, top), width=0.8)
    c.text((x0, -0.85), "distance from the mean, in uncertainties of the value", pos="center")
