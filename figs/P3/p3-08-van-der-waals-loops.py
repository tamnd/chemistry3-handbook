"""P3, Chapter 8, fig:fug-loops. The equation of van der Waals with a = 3.66 and b = 0.0428, at the five temperatures of Andrews."""

from _p3_08 import WARM, P, R, line, note, page, physics, turns, words

from chb.figlib import FULL, figure

A, B = 3.66, 0.0428
TC, PC, VC = 8 * A / (27 * R * B), A / 27 / B ** 2, 3 * B
TEMPS = ((270.0, r"$270$ K"), (286.25, r"$286$ K"), (TC, r"$305$ K"), (321.25, r"$321$ K"), (350.0, r"$350$ K"))


@figure("p3-08-van-der-waals-loops", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Pressure against volume by van der Waals for carbon dioxide. At 270 and 286 K each line falls steeply, rises again on a dashed part and falls a second time. "
            "At 305 K the line runs level at one point, 0.128 L and 74 bar. At 321 and 350 K the lines fall all the way.")
def loops(c):
    page(c, FULL, 3.5)
    assert (round(TC, 1), round(PC, 1), round(VC, 3)) == (304.7, 74.0, 0.128)
    f = physics.Frame(c, (0, 0.5), (0, 140), box=(1.1, 1.1, 10.6, 8.2))
    f.axes("", "", "", "", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(0, 50, 100))
    ends = (30.5, 36.0, 42.2, 48.2, 54.6)
    for (T, name), col, y in zip(TEMPS, WARM, ends, strict=True):
        t = T / TC
        def pts(v0, v1, n=2500):
            return [(v * VC, PC * P(v, t)) for v in (v0 + (v1 - v0) * k / n for k in range(n + 1))]
        if t < 0.999:
            v1, v2 = turns(t)
            line(c, f, pts(0.36, v1), col, 1.8)
            line(c, f, pts(v1, v2), col, 1.6, "dashed")
            line(c, f, pts(v2, 0.5 / VC), col, 1.8)
        else:
            line(c, f, pts(0.36, 0.5 / VC), col, 1.8)
        words(c, 10.75, f(0, y)[1], name.split(",")[0], col, pos="right")
    note(c, tuple(f(VC, PC)), tuple(f(0.19, 112)), "critical point", "right")
    words(c, 0.1, 8.62, "pressure in bar", "mutedtext", pos="right")
    words(c, 5.85, 0.35, "volume of one mole in L")
