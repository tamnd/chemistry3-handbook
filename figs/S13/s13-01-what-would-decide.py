"""S13, Chapter 1, fig:ray-decide. Small fast heavy plus particles go through each of the two guesses: a sketch of the paths."""

from _s13_01 import ELECTRON, FULL, PROTON, figure, page, tint


def path(c, pts, colour="ink"):
    c.curve(pts, color=colour, width=1.2)
    c.arrow(pts[-2], pts[-1], color=colour, width=1.2)


@figure("s13-01-what-would-decide", size=(FULL, 2.0), kind="drawing",
        alt="Two atoms with five arrows from the left. Guess A, a ball with an even red ground: all five paths go through and turn only a "
            "little. Guess B, a circle with a small red spot in its middle: the outer paths go nearly straight, those near the middle turn "
            "strongly, and one that meets the spot comes back.")
def decide(c):
    page(c, FULL, 2.0)
    y = 2.75
    for x, name, words in ((3.2, "guess A", "all go through"), (10.2, "guess B", "a few come back")):
        c.text((x, 0.75), f"{name}: {words}", pos="center")
    x, r = 3.2, 1.6
    c.circle((x, y), r, color=PROTON, width=1.0, fill=tint(PROTON, 0.72))
    for u in (-1.2, -0.6, 0.0, 0.6, 1.2):
        path(c, [(x - 2.9 + 5.8 * i / 20, y + u + (0 if i < 7 else 0.003 * u * (i - 7) ** 1.6)) for i in range(21)])
    x = 10.2
    c.circle((x, y), r, color="muted", width=0.8, dash="dashed", fill="white")
    c.circle((x, y), 0.1, color=PROTON, fill=PROTON, width=0.5)
    for u, k in ((-1.2, 0.05), (-0.6, 0.12), (0.6, 0.12), (1.2, 0.05)):
        s = 1 if u > 0 else -1
        path(c, [(x - 2.9 + 5.8 * i / 40, y + u + s * k * max(0.0, 5.8 * i / 40 - 2.9) ** 1.0) for i in range(41)])
    path(c, [(x - 2.9, y + 0.12), (x - 2.0, y + 0.12), (x - 1.0, y + 0.13), (x - 0.5, y + 0.16), (x - 0.32, y + 0.24)] +
         [(x - 0.32 - 0.35 * 0.13 * i - 0.0, y + 0.24 + 0.09 * i) for i in range(1, 14)][:0] +
         [(x - 0.27, y + 0.34), (x - 0.36, y + 0.5), (x - 0.8, y + 0.95), (x - 1.7, y + 1.8)], ELECTRON if False else PROTON)
