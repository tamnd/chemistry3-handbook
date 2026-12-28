"""Q2, Chapter 6, fig:ens-curve-gap. The three waves of water: the band, and the wave of the curvature behind it, both from spectra."""

from _q2_06 import FULL, GREY, MEASURED, SHAKE, SMALL, figure, filled, page, words

H = 2.6
ROWS = (("bend", 1595, 1649), ("stretch in step", 3657, 3832), ("stretch against", 3756, 3943))        # refs/cccbdbfundamentals2022 and cccbdb2022
assert [b - a for _, a, b in ROWS] == [54, 175, 187]


@figure("q2-06-the-gap-of-the-curve", size=(FULL, H), kind="graph",
        alt="Three lines, one for each wave of water, with a filled circle at the band and a ring at the wave of the curvature. Bend: 1595 and 1649 per centimetre, a gap of 54. Stretch in step: 3657 and 3832, a gap of 175. "
            "Stretch against: 3756 and 3943, a gap of 187.")
def f(c):
    page(c, H)
    for i, (name, low, high) in enumerate(ROWS):
        y = 5.55 - 1.45 * i
        x = lambda w: 3.9 + (w - low) * 0.038                          # noqa: E731, B023
        c.segment((3.7, y), (12.4, y), color=GREY, width=0.6)
        for d in range(0, 201, 50):
            c.segment((x(low + d), y - 0.06), (x(low + d), y + 0.06), color=GREY, width=0.6)
        words(c, 0.2, y, name, pos="right")
        c.arrow((x(low) + 0.14, y + 0.62), (x(high) - 0.02, y + 0.62), color=SHAKE, width=1.0)
        words(c, x(high) + 0.12, y + 0.62, f"+{high - low}", pos="right", size=SMALL, color=SHAKE)
        filled(c, (x(low), y))
        c.circle((x(high), y), 0.1, color=MEASURED, width=1.4, fill="white")
        words(c, x(low), y - 0.36, str(low), size=SMALL)
        words(c, x(high), y - 0.36, str(high), size=SMALL)
    filled(c, (2.2, 1.15))
    words(c, 2.4, 1.15, "band", pos="right", size=SMALL)
    c.circle((4.6, 1.15), 0.1, color=MEASURED, width=1.4, fill="white")
    words(c, 4.8, 1.15, "wave of the curvature, from many lines of the spectrum", pos="right", size=SMALL)
    words(c, 6.73, 0.45, r"cm$^{-1}$; the marks on each line stand 50 cm$^{-1}$ apart, from the band on", size=SMALL, color=GREY)
