"""P5, Chapter 8, fig:fcp-straight-up. One jump in three views: the light that is missing, the molecule, and the two valleys."""

from _p5_08 import FULL, GREY, JUMP, TURN, Frame, W, atom, axes, colours, figure, np, page, say, says, tint
from _p5_iodine import FLOOR, GROUND, seen, valleys

H = 2.95
AT = 266.7


@figure("p5-08-arrow-straight-up", size=(FULL, H), kind="three-views",
        alt="Left: the measured absorption of iodine vapour, a hill with many teeth, highest near 530 nanometres. Middle: the iodine molecule before the jump and right after it. The two nuclei stand in the same places, and the cloud of the electrons has changed. Right: a lower valley and an upper valley that lies further out. A vertical arrow goes from the bottom of the lower valley to the wall of the upper one.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (1e7 / 640, 1e7 / 440), (0, 4.6), (0.6, 1.5, 4.5, 5.9))
    nm, s = seen(440, 640)
    nm, s = nm[nm.argsort()], s[nm.argsort()]
    m = len(nm) // 4 * 4
    x, y = 1e7 / nm[:m].reshape(-1, 4).mean(1), 1e18 * s[:m].reshape(-1, 4).mean(1)
    c.path([f(a, b) for a, b in zip(x, y, strict=True)], width=0.7)
    colours(c, f, 1.25, 1.5, 40)
    c.segment(f(f.xr[0], 0), f(f.xr[1], 0), width=0.9)
    for wave in (600, 500):
        p = f(1e7 / wave, 0)
        say(c, p[0], 1.0, f"{wave} nm", pos="center", size="footnotesize")
    say(c, 0.6, 6.2, "how much is absorbed", color="mutedtext")
    c.arrow((0.9, 0.55), (4.3, 0.55), color=GREY, width=0.9)
    say(c, 2.6, 0.22, "more energy", pos="center", color=GREY)

    for y, big, word in ((2.2, 0.0, "before"), (4.9, 0.32, "right after")):
        ring = [(6.65 + (1.2 + big) * np.cos(t), y + (0.75 + 0.5 * big) * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 80)[:-1]]
        colour = JUMP if big else TURN
        c.path(ring, closed=True, color=colour, width=1.0, dash="dotted" if big else "solid", fill=tint(colour, 0.86))
        c.segment((6.1, y), (7.2, y), color=GREY, width=2.4)
        atom(c, 6.1, y, "I")
        atom(c, 7.2, y, "I")
        say(c, 6.65, y + (1.12 if big else -1.05), word, pos="center")
    for x in (6.1, 7.2):
        c.segment((x, 2.55), (x, 4.55), color=GREY, width=0.8, dash="dashed")
    say(c, 6.65, 0.45, "the nuclei stay", pos="center", color="mutedtext")

    r, low, high = valleys()
    f = Frame(c, (235, 375), (-900, 21500), (9.0, 1.0, 13.2, 6.3))
    for u, colour, dash in ((low, "ink", "solid"), (high + FLOOR, JUMP, "solid")):
        keep = (u < 21300) & (r < 375)
        c.path([f(a, b) for a, b in zip(r[keep], u[keep], strict=True)], color=colour, width=1.4, dash=dash)
    top = float(np.interp(AT, r, high)) + FLOOR
    c.arrow(f(AT, GROUND), f(AT, top), color=JUMP, width=1.5)
    c.segment(f(258, GROUND), f(276, GROUND), width=1.0)
    axes(c, Frame(c, (235, 375), (0, 1), (9.0, 1.0, 13.2, 6.3)), (250, 300, 350))
    say(c, 13.2, 0.28, "length of the bond in pm", pos="left", color="mutedtext")
    say(c, 9.05, 6.6, "energy", color="mutedtext")
    say(c, float(f(AT, 0)[0]) + 0.15, 3.3, "straight up", color=JUMP)
    say(c, 13.2, float(f(0, 11900)[1]) - 0.45, "lower valley", pos="left")
    say(c, 13.2, float(f(0, 18200)[1]) - 0.55, "upper valley", pos="left", color=JUMP)
    says(c, 4.9, 6.75, "measured", pos="left")
