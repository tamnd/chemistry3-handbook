"""P5, Chapter 13, fig:sky-not-a-lid. A lid that throws the heat back, crossed out, and floors of air that take and send."""

from _p5_13 import BACK, BITE, COOL, FULL, GREY, WARM, cross, figure, math, page, photon, say, says, tint

H = 3.0


@figure("p5-13-not-a-lid", size=(FULL, H), kind="drawing",
        alt="Two drawings. Left, crossed out: a thick bent line hangs over the ground, and arrows from the ground bounce off it and come back. Right: five floors of air over the ground, dark at the bottom and pale at the top. Each floor has an arrow up and an arrow down. Only from the top floor an arrow goes out to space.")
def draw(c):
    page(c, FULL, H)
    for x0, x1 in ((0.6, 5.8), (7.0, 12.9)):
        c.segment((x0, 1.1), (x1, 1.1), color=WARM, width=2.4)
        say(c, (x0 + x1) / 2, 0.75, "ground", pos="center", size="footnotesize", color=WARM)
    c.path([(0.8 + 0.1 * k, 4.9 + 0.75 * math.sin(math.pi * k / 48)) for k in range(49)], color=GREY, width=3.0)
    for x in (1.7, 3.2):
        c.arrow((x, 1.2), (x + 0.6, 5.25), color=WARM, width=1.1)
        c.arrow((x + 0.6, 5.25), (x + 1.2, 1.2), color=WARM, width=1.1)
    cross(c, 3.2, 3.2, 1.7)
    say(c, 3.2, 7.0, "not so: a lid", pos="center")
    say(c, 9.95, 7.0, "so: floors that take and send", pos="center")
    for k in range(5):
        y = 1.15 + 0.98 * k
        c.polygon([(7.0, y), (12.9, y), (12.9, y + 0.92), (7.0, y + 0.92)], color=None, fill=tint(COOL, 0.62 + 0.07 * k), layer=BACK)
        for j in range(2):
            x = 7.7 + 2.6 * j + 0.45 * (k % 2)
            c.arrow((x, y + 0.5), (x, y + 1.18 if k < 4 or j == 0 else y + 1.18), color=BITE, width=1.0)
            c.arrow((x + 0.3, y + 0.5), (x + 0.3, y - (0.2 if k else 0.02)), color=COOL, width=1.0)
            c.circle((x + 0.15, y + 0.5), 0.07, color="ink", width=0.5, fill="ink")
    say(c, 11.6, 5.5, "cold", size="footnotesize")
    say(c, 11.6, 1.6, "warm", size="footnotesize")
    photon(c, (12.35, 5.8), (12.35, 6.75), BITE, waves=3)
    say(c, 12.2, 6.35, "seen from space", pos="left", size="footnotesize", color=BITE)
    says(c, 13.2, 0.3, "drawn")
