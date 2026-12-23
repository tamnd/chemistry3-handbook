"""O1, Chapter 7, fig:hil-check-pass-or-valley. A profile with five letters: 0, 55, 35, 75 and -20 kJ/mol."""

from _o1_07 import WARM, frame, page, way

from chb.figlib import WIDE, figure

LEVELS = (0, 55, 35, 75, -20)


@figure("o1-07-check-pass-or-valley", size=(WIDE, 2.3), kind="energy-profile",
        alt="A profile with the letters A to E. A is the low start, B a top, C a dip that lies higher than A, D a second and higher top, and E the lowest place at the end.")
def check(c):
    page(c, WIDE, 2.3)
    ys = [1.75 + 0.039 * e for e in LEVELS]
    xs = (1.4, 3.5, 5.2, 7.1, 9.5)
    frame(c, 0.4, 0.65, 10.5, 5.35, "progress", "")
    c.text((0.55, 5.45), "energy", pos="right", gap=0)
    way(c, xs, ys, half=0.6)
    for n, (x, y) in enumerate(zip(xs, ys, strict=True)):
        c.point((x, y), color=WARM, r=2.4)
        c.text((x, y), "ABCDE"[n], pos="above" if n % 2 or n in (0, 4) else "below", gap=5)
