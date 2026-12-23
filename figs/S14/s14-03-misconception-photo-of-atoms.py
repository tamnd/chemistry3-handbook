"""S14, Chapter 3, fig:brg-photo-or-list. The picture that many people expect, and the curve that comes out."""

from _s14_03 import FILL, LAMBDA, SALT, STRUT, bragg, curve, dark, ion, page, ph

from chb.figlib import FULL, figure


@figure("s14-03-misconception-photo-of-atoms", size=(FULL, 2.6), kind="drawing",
        alt="On the left, in a thought bubble, a photograph with rows of red and blue balls. On the right a curve of the current over the angle with three thin peaks, and beside them the three angles 11.2, 23.0 and 35.8 degrees. There are no balls in it.")
def photo_or_list(c):
    page(c, FULL, 2.6)
    c.text((3.0, 0.35), STRUT + "what many people expect")
    c.text((10.0, 0.35), STRUT + "what comes out")
    c.rounded_rect(0.5, 1.5, 5.5, 6.3, 0.9, color="muted", width=1.0, fill="white", layer=FILL)
    for x, y, r in ((0.95, 1.2, 0.14), (0.62, 0.9, 0.09)):
        c.circle((x, y), r, color="muted", width=1.0, fill="white")
    dark(c, 1.2, 2.1, 4.8, 5.7)
    for i in range(5):
        for j in range(5):
            plus = (i + j) % 2 == 1
            ion(c, 1.62 + 0.69 * i, 2.52 + 0.69 * j, plus, 0.19 if plus else 0.3, sign=False)
    f = ph.Frame(c, (0, 45), (0, 110), box=(7.1, 1.75, 12.6, 5.9))
    f.axes("", "", xticks=(0, 10, 20, 30, 40), xticklabels=("0°", "10°", "20°", "30°", "40°"), yticks=(), over=(0.3, 0.2))
    peaks = [(bragg(SALT / 2, n), h) for n, h in ((1, 100), (2, 34), (3, 13))]
    curve(c, f, peaks, wide=0.35)
    for (a, h) in peaks:
        c.label(f(a, h + 9), rf"{a:.1f}°", pos="center")
    c.text((9.85, 0.93), STRUT + "angle")
    c.text((7.3, 6.3), STRUT + "current", pos="right", gap=0)
    assert LAMBDA == 110
