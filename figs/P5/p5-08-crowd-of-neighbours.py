"""P5, Chapter 8, fig:fcp-crowd. Three molecules in a thin vapour and three in a liquid, each with its levels below it."""

from _p5_08 import FULL, GREY, JUMP, W, atom, figure, np, page, say, says, tint

H = 3.0
MOLECULES = ((8.0, 5.5), (10.1, 4.75), (12.2, 5.35))
SHIFT = (0.22, -0.12, 0.36)


def crowd(n=52, r=0.27):
    """Places of the neighbours in the box of the liquid. They start anywhere and push each other apart until none covers another."""
    rng = np.random.default_rng(8)
    p = rng.uniform((7.3, 3.7), (12.9, 6.5), (n, 2))
    ends = np.array([(x + s * 0.27, y) for x, y in MOLECULES for s in (-1, 1)])
    for _ in range(6000):
        d = p[:, None] - p[None]
        far = np.hypot(d[..., 0], d[..., 1]) + 10 * np.eye(n)
        p += 0.25 * (d / far[..., None] * np.maximum(2 * r + 0.03 - far, 0)[..., None]).sum(1)
        d = p[:, None] - ends[None]
        far = np.hypot(d[..., 0], d[..., 1])
        p += 0.5 * (d / far[..., None] * np.maximum(r + 0.27 - far, 0)[..., None]).sum(1)
        p = np.clip(p, (6.95 + r + 0.04, 3.35 + r + 0.04), (13.25 - r - 0.04, 6.85 - r - 0.04))
    return p


@figure("p5-08-crowd-of-neighbours", size=(FULL, H), kind="particles",
        alt="Left, three iodine molecules in a thin vapour, far from everything. Below each stand its levels, and they have the same heights. Right, three iodine molecules in a liquid, each with neighbours all around it that touch it, in another order each time. Their levels stand a little higher or lower, differently for each.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.2, 3.35, 6.45, 6.85, 0.12, color=GREY, width=0.9)
    c.rounded_rect(6.95, 3.35, 13.25, 6.85, 0.12, color=GREY, width=0.9, fill=tint(GREY, 0.92))
    for q in crowd():
        c.circle(tuple(q), 0.27, color=GREY, width=0.7, fill=tint("#5B8DB8", 0.65))
    for k in range(3):
        for x0, liquid in ((1.25, False), (8.0, True)):
            x, y = MOLECULES[k] if liquid else (x0 + 2.08 * k, 5.1 + (0.7, -0.6, 0.35)[k])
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
