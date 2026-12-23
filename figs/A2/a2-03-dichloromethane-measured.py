"""A2, Chapter 3, fig:twp-dichloromethane. Dichloromethane: measured bars and computed rings."""

from _a2_03 import FULL, STRUT, balls, figure, halogens, mass, page, record, ring, scale


@figure("a2-03-dichloromethane-measured", size=(FULL, 2.75), aspect="auto", kind="spectrum",
        alt="The measured mass spectrum of dichloromethane from 40 to 92. Bars at 84, 86 and 88 with 100, 64 and 10, at 49 "
            "and 51 with 89 and 29, and small ones at 47 and 48. Rings for the computed heights lie on the tops of the bars.")
def dichloromethane_measured(c):
    page(c, FULL, 2.75)
    peaks = record("CH2CL2", 5)
    s = mass(c, (1.3, 13.2, 1.35, 5.95), peaks, 40, 92, range(40, 91, 10), width=4, mark=False)
    scale(c, s)
    for first, chlorine, most in ((84, 2, 100), (49, 1, 88.82)):
        for k, h in enumerate(halogens(chlorine, 0)):
            ring(c, s, first + 2 * k, h * most / 100)
    for at, h, words in ((84, 100, "84"), (86, 64, "86"), (88, 10, "88"), (49, 89, "49"), (51, 29, "51"), (47, 16, "47")):
        s.name(at, h / 100, words, dy=0.35)
    balls(c, "dichloromethane", s.x(66.5), 4.2, 0.5, tilt=15)
    ring(c, s, 63, 22)
    c.text((s.x(64), s.y(0.22)), STRUT + "computed", pos="right", gap=0)
