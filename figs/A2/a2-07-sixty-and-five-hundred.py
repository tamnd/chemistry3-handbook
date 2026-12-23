"""A2, Chapter 7, fig:shi-sixty-and-five-hundred. 1,4-Dimethylbenzene on two magnets, in hertz and in ppm."""

from _a2_07 import FULL, STRUT, Sheet, figure, np, page, shifts, PROTON


@figure("a2-07-sixty-and-five-hundred", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="Four small spectra. In the left column the axis is in hertz from 4000 to 0: at 60 MHz the two signals stand at 424 and 138, and "
            "at 500 MHz at 3533 and 1154. In the right column the axis is in ppm: on both magnets the signals stand at 7.07 and 2.31.")
def two_magnets(c):
    page(c, FULL, 2.9)
    x = np.linspace(8, 0, 2400)
    ring, methyl = 7.065, 2.308
    assert {round(r[0], 2) for r in shifts(834) if r[0] > 2} <= {7.06, 7.07, 2.30, 2.31}
    for row, (mhz, y0) in enumerate(((60, 4.25), (500, 1.1))):
        width = 1.2                                                           # Hz; at 60 MHz drawn as wide as the pen allows
        w = max(width / mhz, 0.02)
        f = 4 * (w / 2) ** 2 / ((x - ring) ** 2 + (w / 2) ** 2) + 6 * (w / 2) ** 2 / ((x - methyl) ** 2 + (w / 2) ** 2)
        for left, box, unit, ticks, scale in ((4000, (0.4, 6.4, y0, y0 + 2.1), "hertz from the reference", (4000, 3000, 2000, 1000, 0), mhz),
                                              (8, (7.1, 13.1, y0, y0 + 2.1), "ppm from the reference", (8, 6, 4, 2, 0), 1)):
            s = Sheet(c, box, left, 0, "proton", ticks, unit if row else "", mark=False)
            if scale == 1:
                c.path([(s.x(a), s.y(b / 6 * 0.7)) for a, b in zip(x, f, strict=True)], color=PROTON, width=1.0)
            else:
                xs = np.linspace(4000, 0, 3000)
                g = 4 * 100 / ((xs - ring * mhz) ** 2 + 100) + 6 * 100 / ((xs - methyl * mhz) ** 2 + 100)
                c.path([(s.x(a), s.y(b / 6 * 0.7)) for a, b in zip(xs, g, strict=True)], color=PROTON, width=1.0)
            for v in (ring, methyl):
                word = f"{v * mhz + 0.001:.0f}" if scale != 1 else f"{v + 1e-9:.2f}"
                s.name(v * scale, (4 if v == ring else 6) / 6 * 0.7, word, dx=-0.2 if scale == 60 and v == ring else 0.15 if scale == 60 else 0)
            c.text((box[0] + (0.0 if scale == 1 or row == 0 else 0), y0 + 2.45), STRUT + f"{mhz} MHz", pos="right", gap=0, color="mutedtext")
