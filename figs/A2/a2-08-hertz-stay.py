"""A2, Chapter 8, fig:cpl-hertz-stay. A quartet and a triplet at 60 and at 500 MHz, solved with all states of five nuclei."""

from _a2_08 import AXIS, FULL, GREY, PROTON, STRUT, drawn, figure, page, sheet, solved

SHIFTS, STEP = (2.399, 1.068), 7.5


@figure("a2-08-hertz-stay", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="Two spectra with the same axis in ppm, one at 60 MHz and one at 500 MHz. At 60 MHz the quartet near 2.40 ppm and the triplet near 1.07 ppm are "
            "wide combs. At 500 MHz both are so narrow that each looks like one line with small teeth. At each comb stands 7.5 Hz.")
def stay(c):
    page(c, FULL, 3.2)
    for y0, mhz, ticks in ((5.0, 60, ()), (1.15, 500, (2.5, 2.0, 1.5, 1.0))):
        s = sheet(c, (0.3, 13.1, y0, y0 + 2.5), 2.9, 0.7, ticks, 1, axis=AXIS if mhz == 500 else "")
        lines = solved([SHIFTS[0] * mhz] * 2 + [SHIFTS[1] * mhz] * 3, {(i, j): STEP for i in (0, 1) for j in (2, 3, 4)})
        near = {}
        for at, h in lines:                         # lines nearer than 0.1 Hz are drawn as one
            near[round(at, 1)] = near.get(round(at, 1), 0) + h
        drawn(c, lambda f, s=s, m=mhz: s.x(f / m), y0, 2.3, sorted(near.items()), 0.71 * mhz, 2.89 * mhz, 1.2)
        c.text((6.75, y0 + 2.4), STRUT + f"{mhz} MHz", color=GREY)
        for at, x in zip(SHIFTS, (-1.7, 1.75), strict=True):
            c.text((s.x(at) - x, y0 + 1.45), STRUT + "step", color=PROTON, gap=0)
            c.text((s.x(at) - x, y0 + 1.0), STRUT + f"{STEP} Hz", color=PROTON, gap=0)
