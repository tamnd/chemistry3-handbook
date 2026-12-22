"""F1, Chapter 1, fig:uni-upside-down. The factor between joule and litre bar, both ways up."""

from _f1_01 import NUMBER, UNIT, WHOLE, R

from chb.figlib import FULL, figure

assert round(R / 100, 5) == 0.08314 and round(R * 100, 1) == 831.4


def fraction(c, x, y, top, low, w, strike=()):
    c.text((x, y + 0.36), top, pos="center", color=UNIT)
    c.segment((x - w, y), (x + w, y), color="ink", width=0.9)
    c.text((x, y - 0.4), low, pos="center", color=UNIT)
    for dx, dy, half in strike:
        c.segment((x + dx - half, y + dy - 0.18), (x + dx + half, y + dy + 0.18), color=WHOLE, width=1.6)


@figure("f1-01-upside-down", size=(FULL, 2.0), panels=2, kind="drawing",
        alt="Left: 8.314 joules per mole and kelvin times 1 litre bar over 100 joules. The two joules are struck out, and the result is "
            "0.08314 litre bar per mole and kelvin. Right: the same with 100 joules over 1 litre bar. Nothing cancels, and the result is "
            "831.4 joules squared per litre, bar, mole and kelvin.")
def upside_down(good, bad):
    for c in (good, bad):
        c.fixed = 1.0
        c.view(0, 6.2, -0.1, 3.7)
        c.text((0.55, 2.9), "8.314", pos="center", color=NUMBER)
        c.text((3.25, 2.9), r"$\times$", pos="center")
    fraction(good, 2.05, 2.9, "J", "mol K", 0.7, [(0, 0.36, 0.2)])
    fraction(good, 4.6, 2.9, "1 L bar", "100 J", 0.9, [(0.38, -0.4, 0.2)])
    good.text((0.1, 1.05), "$=$", pos="right", gap=0)
    good.text((1.4, 1.05), "0.08314", pos="center", color=NUMBER)
    fraction(good, 3.2, 1.05, "L bar", "mol K", 0.8)
    fraction(bad, 2.05, 2.9, "J", "mol K", 0.7)
    fraction(bad, 4.6, 2.9, "100 J", "1 L bar", 0.9)
    bad.text((0.1, 1.05), "$=$", pos="right", gap=0)
    bad.text((1.3, 1.05), "831.4", pos="center", color=NUMBER)
    fraction(bad, 3.4, 1.05, "J²", "L bar mol K", 1.15)
