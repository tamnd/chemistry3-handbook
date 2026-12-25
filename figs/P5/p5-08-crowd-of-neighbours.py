"""P5, Chapter 8, fig:fcp-crowd. Three molecules in a thin vapour and three in a liquid, each with its levels below it."""

from _p5_08 import FULL, GREY, JUMP, W, atom, figure, math, page, say, says, tint

H = 3.0
# the places of ten neighbours around each molecule of the liquid (angle in degrees, distance), and the shift of its levels
CROWDS = (((10, 1.0), (52, 0.92), (95, 0.78), (140, 0.95), (182, 1.05), (222, 0.92), (268, 0.8), (315, 0.95)),
          ((28, 0.98), (72, 0.8), (112, 0.86), (155, 1.0), (200, 0.98), (245, 0.82), (288, 0.8), (335, 0.98)),
          ((0, 1.08), (40, 0.94), (85, 0.8), (128, 0.88), (170, 1.05), (212, 0.95), (255, 0.8), (303, 0.88)))
SHIFT = (0.22, -0.12, 0.36)


@figure("p5-08-crowd-of-neighbours", size=(FULL, H), kind="particles",
        alt="Left, three iodine molecules in a thin vapour, far from everything. Below each stand its levels, and they have the same heights. Right, three iodine molecules in a liquid, each with eight neighbours drawn around it that touch it, in another order each time. Their levels stand a little higher or lower, differently for each.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.2, 3.35, 6.45, 6.85, 0.12, color=GREY, width=0.9)
    c.rounded_rect(6.95, 3.35, 13.25, 6.85, 0.12, color=GREY, width=0.9, fill=tint(GREY, 0.92))
    for k in range(3):
        for x0, liquid in ((1.25, False), (8.0, True)):
            x = x0 + 2.08 * k
            y = 5.1 + (0 if liquid else (0.7, -0.6, 0.35)[k])
            if liquid:
                for a, d in CROWDS[k]:
                    p = (x + 1.02 * d * math.cos(math.radians(a)), y + 1.12 * d * math.sin(math.radians(a)))
                    c.circle(p, 0.3, color=GREY, width=0.7, fill=tint("#5B8DB8", 0.65))
            c.segment((x - 0.27, y), (x + 0.27, y), color=GREY, width=2.4)
            atom(c, x - 0.27, y, "I", r=0.24)
            atom(c, x + 0.27, y, "I", r=0.24)
            s = SHIFT[k] if liquid else 0
            c.segment((x - 0.7, 0.95), (x + 0.7, 0.95), width=1.3)
            for v in range(4):
                h = 2.05 + s + 0.22 * v
                c.segment((x - 0.7, h), (x + 0.7, h), color=JUMP, width=1.1)
            c.arrow((x, 0.95), (x, 2.05 + s + 0.22), color=JUMP, width=1.1)
    say(c, 3.3, 7.2, "a thin vapour", pos="center")
    say(c, 10.1, 7.2, "a liquid", pos="center")
    say(c, 3.3, 0.45, "the same levels each time", pos="center", color="mutedtext")
    say(c, 10.1, 0.45, "other levels each time", pos="center", color="mutedtext")
