"""A2, Chapter 3, fig:twp-dibromomethane. Dibromomethane: measured bars and computed rings."""

from _a2_03 import FULL, STRUT, figure, halogens, mass, page, record, ring, scale


@figure("a2-03-dibromomethane-measured", size=(FULL, 2.75), aspect="auto", kind="spectrum",
        alt="The measured mass spectrum of dibromomethane from 70 to 180. Bars at 172, 174 and 176 with 52, 100 and 53, at 93 "
            "and 95 with 80 and 77, and small ones at 79, 81 and 91. Rings for the computed heights lie on the tops of the "
            "bars. Only the ring at 176 lies a little lower than its bar.")
def dibromomethane_measured(c):
    page(c, FULL, 2.75)
    peaks = record("CH2BR2", 3)
    s = mass(c, (1.3, 13.2, 1.35, 5.95), peaks, 70, 180, range(80, 181, 20), width=3.4, mark=False)
    scale(c, s)
    for first, bromine, most in ((172, 2, 100), (93, 1, 79.63)):
        for k, h in enumerate(halogens(0, bromine)):
            ring(c, s, first + 2 * k, h * most / 100)
    for at, h, words, dx in ((172, 52, "172", -0.35), (174, 100, "174", 0), (176, 53, "176", 0.35), (93, 80, "93", -0.3), (95, 77, "95", 0.3), (79, 13, "79", -0.2), (81, 11, "81", 0.2)):
        s.name(at, h / 100, words, dx=dx, dy=0.35)
    c.text((s.x(130), 4.2), STRUT + "CH$_2$Br$_2$", size="Large")
    ring(c, s, 122, 22)
    c.text((s.x(124), s.y(0.22)), STRUT + "computed", pos="right", gap=0)
