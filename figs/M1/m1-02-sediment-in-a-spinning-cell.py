"""M1, Chapter 2, fig:gnt-cell. A cell in a spinning wheel at three moments."""

from _m1_02 import CHAIN, FULL, GREY, INK, bold, figure, math, page, places, rect, say, tint


def fan(c, x, y, r0, r1, half, fill, color=None, width=0.0):
    """A piece of a ring round (x, y), open to the right."""
    turn = [math.radians(-half + 2 * half * k / 12) for k in range(13)]
    c.polygon([(x + r0 * math.cos(a), y + r0 * math.sin(a)) for a in turn] + [(x + r1 * math.cos(a), y + r1 * math.sin(a)) for a in reversed(turn)], color=color, fill=fill, width=width)


@figure("m1-02-sediment-in-a-spinning-cell", size=(FULL, 2.6), aspect="auto", kind="apparatus",
        alt="Left: a wheel seen from above, with an axis and one small cell near the rim, and an arrow for the turning. Right: the cell three times. At the start the molecules fill it. Later the inner part is clear and a sharp border stands in the "
            "middle. At the end the border is near the outer wall.")
def cell(c):
    page(c, FULL, 2.6)
    x, y = 1.75, 3.3
    c.circle((x, y), 1.6, n=72, color=GREY, fill="#F3F4F6", width=1.3)
    c.circle((x, y), 0.1, n=20, color=INK, fill=INK, width=0.8)
    rect(c, x + 0.75, y - 0.2, x + 1.35, y + 0.2, INK, tint(CHAIN, 0.6), 1.0)
    turn = [math.radians(a) for a in range(115, 205, 5)]
    c.path([(x + 1.2 * math.cos(a), y + 1.2 * math.sin(a)) for a in turn], color=GREY, width=1.4)
    a = turn[-1]
    c.arrow((x + 1.2 * math.cos(a), y + 1.2 * math.sin(a)), (x + 1.2 * math.cos(a) + 0.07, y + 1.2 * math.sin(a) - 0.2), color=GREY, width=1.4)
    say(c, x, 1.25, "the wheel from above", color=GREY)
    for k, (cut, words) in enumerate(((2.0, "at the start"), (3.0, "later"), (3.95, "still later"))):
        x0 = 2.35 + 3.45 * k
        fan(c, x0, y, 2.0, 4.6, 14, "white", GREY, 1.3)
        fan(c, x0, y, cut, 4.6, 14, tint(CHAIN, 0.85))
        fan(c, x0, y, 2.0, 4.6, 14, None, GREY, 1.3)
        n = (34, 30, 24)[k]
        for px, py in places(5 + k, (x0 + cut, y - 1.05, x0 + 4.5, y + 1.05), 4 * n // 2, 0.16):
            if cut + 0.08 < math.dist((px, py), (x0, y)) < 4.5 and abs(math.degrees(math.atan2(py - y, px - x0))) < 12.6:
                c.circle((px, py), 0.055, n=12, color=CHAIN, fill=CHAIN, width=0.3)
        if k:
            c.path([(x0 + cut * math.cos(math.radians(b)), y + cut * math.sin(math.radians(b))) for b in range(-14, 15, 2)], color=INK, width=1.8)
            say(c, x0 + cut, 4.75, bold("border"))
        say(c, x0 + 3.3, 1.75, words, color=GREY)
    c.arrow((5.2, 0.75), (12.9, 0.75), color=GREY, width=1.1)
    say(c, 9.05, 0.4, "away from the axis", color=GREY)
