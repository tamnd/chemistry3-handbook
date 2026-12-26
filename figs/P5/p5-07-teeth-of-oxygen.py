"""P5, Chapter 7, fig:ram-teeth-oxygen. The same for oxygen, where every second line is missing."""

from _p5 import GREY, STRUT, TURN, page, says
from _p5_07 import B_O2, MINUS, Axis, comb, more_energy, strip

from chb.figlib import figure

DARK, LINES = strip("O2", 5), comb(B_O2, 0, 1)
EDGE = 33


@figure("p5-07-teeth-of-oxygen", size=(5.3, 3.0), kind="spectrum",
        alt="Two pictures over one scale of the shift from minus 170 to 170. Above, the measured darkness: weak bumps with equal steps on both sides of a grey block, where the lamp covers everything. Below, computed lines for odd J only, all of one kind, with a wide first gap on both sides of the lamp. Short grey marks show where the lines with an even J would be.")
def teeth(c):
    page(c, 5.3, 3.0)
    a = Axis(c, 0.7, 12.9, -170, 170, 1.35)
    y = 5.3
    c.polygon([(a(-EDGE), 4.15), (a(EDGE), 4.15), (a(EDGE), 6.5), (a(-EDGE), 6.5)], fill="#D5D9DE", color=None)
    c.text((a(0), 5.65), STRUT + "covered", size="small")
    c.text((a(0), 5.25), STRUT + "by the lamp", size="small")
    most = max(d for x, d in DARK if EDGE < abs(x) < 165)
    for s in (-1, 1):
        c.path([(a(x), y + 1.1 * d / most) for x, d in DARK if EDGE < s * x < 165], width=1.2)
    for _, x, s in LINES:
        if abs(x) < 169 and s > 0.01:
            c.segment((a(x), 1.35), (a(x), 1.35 + 2.4 * s), color=TURN, width=1.6)
    for j in range(0, 28, 2):
        for s in (-1, 1):
            x = s * 4 * B_O2 * (j + 1.5)
            if abs(x) < 169:
                c.segment((a(x), 1.35), (a(x), 1.55), color=GREY, width=0.9)
    c.segment((a(0), 1.35), (a(0), 3.75), color=GREY, width=3.4)
    c.text((0.7, 6.85), STRUT + "measured on the print, darker is higher, depth enlarged", pos="right", size="small", gap=0)
    c.text((0.7, 3.85), STRUT + "computed", pos="right", size="small", color=TURN, gap=0)
    a.draw((-150, -100, -50, 0, 50, 100, 150), "Raman shift in cm$^{-1}$", names=[f"{MINUS}{-t}" if t < 0 else str(t) for t in range(-150, 151, 50)])
    more_energy(c, 0.7, 0.55)
    says(c, 13.2, 0.3, "computed: 298 K")
