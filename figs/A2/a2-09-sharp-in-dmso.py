"""A2, Chapter 9, fig:exh-sharp. A broad OH in chloroform and a sharp one in DMSO, measured, on one scale in hertz."""

from _a2_09 import FULL, GREY, STRUT, Sheet, curve, figure, np, page, points

SPAN = 0.12                                                # half the width of each part in ppm: 60 Hz


@figure("a2-09-sharp-in-dmso", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Two parts of measured proton spectra, each 120 Hz wide. Left, in deuterated chloroform, one broad hill with its top at 1.85 ppm. Right, in DMSO, "
            "three narrow teeth with the middle one at 4.42 ppm, 5.1 Hz apart.")
def sharp(c):
    page(c, FULL, 2.6)
    for x0, record, at, ticks, head in ((0.3, 540, 1.85, (1.95, 1.85, 1.75), "in CDCl$_3$, record 540"),
                                        (7.1, 585, 4.42, (4.5, 4.4, 4.3), "in DMSO, record 585")):
        s = Sheet(c, (x0, x0 + 6.0, 1.15, 5.7), at + SPAN, at - SPAN, "proton", ticks, "shift in ppm", mark=False)
        x, y = points(record)
        keep = (x <= s.left) & (x >= s.right)
        x, y = x[keep], y[keep]
        curve(c, s, x, y / y.max() * 0.72, width=1.2)
        c.text((x0 + 3.0, 6.2), STRUT + head)
        if record == 540:
            half = [v for v, h in zip(x, y, strict=True) if h > y.max() / 2]
            u, v = s.x(max(half)), s.x(min(half))
            c.arrow((u, s.y(0.36)), (v, s.y(0.36)), color=GREY, width=0.9, both=True)
            c.text(((u + v) / 2, s.y(0.36) + 0.28), STRUT + "32 Hz", color=GREY)
        else:
            tops = [x[i] for i in range(1, len(x) - 1) if y[i] >= max(y[i - 1], y[i + 1]) and y[i] > 0.3 * y.max()]
            tops = [tops[0], *[b for a, b in zip(tops, tops[1:], strict=False) if a - b > 0.005]]
            assert len(tops) == 3 and abs(np.mean(np.diff(tops)) * -499.84 - 5.1) < 0.5
            c.arrow((s.x(tops[0]) - 0.6, s.y(0.82)), (s.x(tops[0]), s.y(0.82)), color=GREY, width=0.9)
            c.arrow((s.x(tops[1]) + 0.6, s.y(0.82)), (s.x(tops[1]), s.y(0.82)), color=GREY, width=0.9)
            c.text((s.x(tops[1]) + 0.75, s.y(0.82)), STRUT + "5.1 Hz", color=GREY, pos="right", gap=0)
