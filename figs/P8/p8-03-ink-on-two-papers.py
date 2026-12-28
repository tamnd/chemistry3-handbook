import random

from _p8_03 import GREY, MAIN, MARK, STRUT, WAX, body, box, cap, math, page, smooth, tint

from chb.figlib import FULL, figure

COLOURS = "real"
INK = "#27348B"


def sheet(c, x0, seed, coat):
    """A piece of paper from the side: fibres in a slab. coat=True gives each fibre a brown skin."""
    rng = random.Random(seed)
    box(c, x0, 0.95, x0 + 5.6, 1.95, "#D6CFC0", 0.75)
    for _ in range(46):
        x, y, a = x0 + rng.uniform(0.6, 5.0), rng.uniform(1.05, 1.85), rng.uniform(-12, 12)
        ln = rng.uniform(0.6, 1.1)
        dx, dy = ln / 2 * math.cos(math.radians(a)), ln / 2 * math.sin(math.radians(a))
        p, q = (x - dx, min(1.88, max(1.02, y - dy))), (x + dx, min(1.88, max(1.02, y + dy)))
        c.segment(p, q, color="#7A5410" if coat else "#9A927F", width=2.6)
        c.segment(p, q, color=tint(WAX, 0.35) if coat else "#EFEBE1", width=1.3)


@figure("p8-03-ink-on-two-papers", size=(FULL, 2.6), kind="drawing",
        alt="Left, a line of ink on a paper towel: from above it has feathers on both sides, and from the side the ink has gone deep and far "
            "into the paper. Right, the same line on writing paper: from above its sides are straight, and from the side it lies as a low "
            "cap on the paper.")
def ink(c):
    page(c, FULL, 2.6)
    for x0, coat, words in ((0.2, False, "paper towel"), (7.6, True, "writing paper")):
        x = x0 + 2.8
        c.rounded_rect(x0, 3.0, x0 + 5.6, 6.2, 0.05, color=GREY, width=0.8, fill="#FBFAF6")
        if not coat:
            rng = random.Random(3)
            for i in range(60):
                y = 3.12 + i * 0.0505
                s = 1 if i % 2 else -1
                ln = rng.uniform(0.25, 1.0)
                c.path(smooth([(x + s * 0.2, y), (x + s * (0.3 + ln / 2), y + rng.uniform(-0.1, 0.1)), (x + s * (0.3 + ln), min(6.1, max(3.1, y + rng.uniform(-0.25, 0.25))))], 5),
                       color=tint(INK, 0.35), width=1.3, layer=MAIN)
        box(c, x - 0.25, 3.02, x + 0.25, 6.18, INK, 0.1, MARK)
        sheet(c, x0, 4 if coat else 8, coat)
        if coat:
            body(c, cap(x, 1.95, 0.7, 60), INK, INK, 0.1, 0.8, MARK)
        else:
            soak(c, x)
        c.segment((x0, 1.95), (x0 + 5.6, 1.95), color=GREY, width=0.7)
        c.text((x, 0.45), STRUT + words)
    c.text((6.7, 4.6), STRUT + "from", color=GREY)
    c.text((6.7, 4.2), STRUT + "above", color=GREY)
    c.text((6.7, 1.65), STRUT + "from", color=GREY)
    c.text((6.7, 1.25), STRUT + "the side", color=GREY)


def soak(c, x):
    """Ink that has walked between the fibres: short blue strokes, denser in the middle."""
    rng = random.Random(1)
    for _ in range(150):
        u = rng.gauss(0, 0.6)
        y = 1.9 - abs(rng.gauss(0, 0.38)) * max(0.1, 1 - abs(u) / 2)
        if abs(u) > 1.6 or y < 1.0:
            continue
        c.segment((x + u - 0.13, y), (x + u + 0.13, y + rng.uniform(-0.03, 0.03)), color=INK, width=1.5, layer=MARK)
