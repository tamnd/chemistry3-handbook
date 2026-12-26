"""P5, Chapter 5, fig:hcl-twins. R(2) of the two kinds of hydrogen chloride, enlarged."""

from _p5_05 import FULL, MARKED, SHARE37, Frame, base, curve, figure, measured_places, page, say, says

H = 2.5


@figure("p5-05-twins-close-up", size=(FULL, H), kind="spectrum",
        alt="Two narrow peaks on an axis from 2941 to 2947 waves in a centimetre. The left one at 2942.74 belongs to chlorine 37 and has about a third of the height. The right one at 2944.92 belongs to chlorine 35. A double arrow says: 2.18 apart.")
def draw(c):
    page(c, FULL, H)
    a, b = measured_places(0)["R", 2], measured_places(1)["R", 2]
    assert f"{a - b:.2f}" == "2.18"
    f = Frame(c, (2941, 2947), (0, 1), (0.9, 1.25, 12.6, 5.3))
    curve(c, [("R", 2, a, 1.0), ("R", 2, b, SHARE37)], f, 2941, 2947, 0.5, line_width=1.5)
    base(c, f, "place, cm⁻¹", range(2941, 2947))
    say(c, *(f(b, SHARE37) + (0, 0.65)), "with ³⁷Cl", pos="center")
    say(c, *(f(b, SHARE37) + (0, 0.25)), f"{b:.2f}", pos="center")
    say(c, *(f(a, 0.95) + (0.5, 0)), "with ³⁵Cl")
    say(c, *(f(a, 0.95) + (0.5, -0.4)), f"{a:.2f}")
    y = 0.13
    c.arrow(f(b, y), f(a, y), color=MARKED, width=1.4, both=True)
    say(c, *(f((a + b) / 2, y) + (0, 0.28)), f"{a - b:.2f} cm⁻¹", pos="center", color=MARKED)
    says(c, 0.9, 0.35, "measured places, calculated heights", pos="right")
