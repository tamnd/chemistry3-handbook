"""P5, Chapter 7, fig:ram-teeth-nitrogen. The darkness of a plate of 1929 and the computed lines of nitrogen."""

from _p5 import GREY, STRUT, TURN, page, says
from _p5_07 import B_N2, MINUS, Axis, comb, more_energy, strip

from chb.figlib import figure

DARK, LINES = strip("N2", 9), comb(B_N2, 2, 1)


@figure("p5-07-teeth-of-nitrogen", size=(5.3, 3.0), kind="spectrum",
        alt="Two pictures over one scale of the shift from minus 210 to 210. Above, the measured darkness of the plate: a row of bumps on both sides of a grey block in the middle, where the lamp covers everything. Below, computed lines, strong and weak in turn, on both sides. The bumps stand over the strong lines.")
def teeth(c):
    page(c, 5.3, 3.0)
    a = Axis(c, 0.7, 12.9, -210, 210, 1.35)
    y = 5.3
    c.polygon([(a(-54), 4.15), (a(54), 4.15), (a(54), 6.5), (a(-54), 6.5)], fill="#D5D9DE", color=None)
    c.text((a(0), 5.65), STRUT + "covered", size="small")
    c.text((a(0), 5.25), STRUT + "by the lamp", size="small")
    most = max(d for x, d in DARK if 54 < abs(x) < 205)
    for s in (-1, 1):
        c.path([(a(x), y + 1.1 * d / most) for x, d in DARK if 54 < s * x < 205], width=1.2)
    for j, x, s in LINES:
        if abs(x) < 209 and s > 0.01:
            c.segment((a(x), 1.35), (a(x), 1.35 + 2.4 * s), color=TURN, width=1.6 if j % 2 == 0 else 1.0)
    c.segment((a(0), 1.35), (a(0), 3.75), color=GREY, width=3.4)
    c.text((0.7, 6.85), STRUT + "measured on the print, darker is higher", pos="right", size="small", gap=0)
    c.text((0.7, 3.85), STRUT + "computed", pos="right", size="small", color=TURN, gap=0)
    a.draw((-200, -150, -100, -50, 0, 50, 100, 150, 200), "Raman shift in cm$^{-1}$", names=[f"{MINUS}{-t}" if t < 0 else str(t) for t in range(-200, 201, 50)])
    more_energy(c, 0.7, 0.55)
    says(c, 13.2, 0.3, "computed: 298 K")
