"""B2, Chapter 11, fig:mtc-check-claims. A sac with pumps, a wheel and a hole."""

from _b2_11 import CARBON, GREY, PROTON, WRONG, adp, machine, oval, page, phosphate, proton, say, tint, two, wheel
from chb.figlib import FULL, figure

H = 2.7


@figure("b2-11-check-claims", size=(FULL, H), kind="drawing",
        alt="A large oval sac. In its wall stand two pumps with arrows outward, a wheel with its head inside, and at the right a gap in the wall. "
            "Inside are food, oxygen, ADP and phosphate, and hydrogen ions are on both sides.")
def draw(c):
    page(c, FULL, H)
    c.polygon(oval(6.8, 3.4, 5.0, 2.75, 90), fill=tint(GREY, 0.55), color=GREY, width=1.3)
    c.polygon(oval(6.8, 3.4, 4.72, 2.47, 90), fill="white", color=GREY, width=1.3)
    c.polygon([(11.3, 2.85), (12.1, 2.85), (12.1, 3.95), (11.3, 3.95)], fill="white", color=None)
    for y in (2.85, 3.95):
        c.segment((11.38 if y > 3 else 11.38, y), (11.72, y), color=GREY, width=1.3)
    for x, y in ((4.4, 5.65), (6.3, 6.0)):
        machine(c, x - 0.38, y - 0.62, x + 0.38, y + 0.48)
        c.arrow((x, y - 0.95), (x, y + 0.72), color=PROTON, width=1.8)
    say(c, 5.35, 4.65, "pumps")
    wheel(c, 8.9, 5.5, 0.6)
    say(c, 7.6, 4.6, "a wheel")
    c.arrow((12.6, 3.4), (10.6, 3.4), color=PROTON, width=2.0)
    say(c, 12.35, 2.4, "a hole", color=WRONG)
    for u, v in ((0.9, 5.2), (1.6, 6.0), (2.6, 6.35), (12.0, 5.6), (11.0, 6.3), (12.7, 4.6), (0.8, 1.5), (12.4, 1.2)):
        proton(c, u, v)
    proton(c, 3.1, 4.2)
    proton(c, 10.2, 2.7)
    c.rounded_rect(3.0, 2.95, 4.2, 3.5, 0.1, fill=tint(CARBON, 0.85), color=CARBON, width=1.0)
    say(c, 3.6, 3.22, "food")
    two(c, 4.95, 2.35, 0.17, False)
    say(c, 4.95, 1.85, "oxygen")
    adp(c, 6.5, 2.9, 0.32, "")
    say(c, 6.5, 2.35, "ADP")
    phosphate(c, 7.85, 2.75, 0.11, "")
    say(c, 7.85, 2.35, "phosphate")
