"""Q1, Chapter 8, fig:hli-error-pair-in-one-place. A pair in one spot, crossed out, and six single looks at helium, drawn at random."""

from _q1_08 import B12, INK, NEAR, ZETA, cards, cloud, cross, electron, math, np, nucleus, page, text

from chb.figlib import figure

H = 2.8
SCALE = 0.52                                                      # cm for one bohr


def looks(n):
    """Places of both electrons with the chance |exp(-zeta (r1 + r2)) (1 + b r12)|^2, by a random walk with a fixed start."""
    rng = np.random.default_rng(18)
    weight = lambda p: (math.exp(-ZETA * (np.linalg.norm(p[0]) + np.linalg.norm(p[1]))) * (1 + B12 * np.linalg.norm(p[0] - p[1]))) ** 2
    p, out, far = rng.normal(size=(2, 3)) * 0.5, [], []
    for k in range(6000):
        q = p + rng.normal(size=(2, 3)) * 0.4
        if rng.random() < weight(q) / weight(p):
            p = q
        if k >= 500:
            far.append(np.linalg.norm(p[0] - p[1]))
            if k % 900 == 0:
                out.append(p.copy())
    assert abs(np.mean(far) - 1.4) < 0.12                         # the mean distance between the two in helium is 1.42 bohr
    return out[:n]


@figure("q1-08-error-pair-in-one-place", size=(NEAR, H), kind="drawing",
        alt="Left, with the words not this and crossed out: a cloud with two electrons that sit side by side in one spot. Right, with the words but this: six single looks at a helium atom. In each one the two electrons are at other places, mostly on different sides of the nucleus.")
def wrong(c):
    page(c, NEAR, H)
    (a, b), w = cards(c, H, NEAR)
    x, y = a + w / 2, 3.7
    cloud(c, x, y, 1.6875, 1.7, far=0.03, dark=0.5)
    nucleus(c, x, y)
    for d in (-0.2, 0.2):
        electron(c, x + 1.05 + d, y + 0.75, 0.19)
    text(c, x, 0.75, "a pair in one spot", INK)
    cross(c, a + 0.5, 1.3, a + w - 0.5, 6.0)
    for i, p in enumerate(looks(6)):
        x, y = b + w * (2 * (i % 3) + 1) / 6, 4.95 - 2.35 * (i // 3)
        cloud(c, x, y, ZETA, SCALE, far=0.008, dark=0.7)
        nucleus(c, x, y, r=0.07)
        for q in p:
            electron(c, x + SCALE * q[0], y + SCALE * q[1], 0.12)
    for i in (1, 2):
        c.segment((b + w * i / 3, 1.45), (b + w * i / 3, 6.05), color="light", width=0.6)
    c.segment((b + 0.2, 3.78), (b + w - 0.2, 3.78), color="light", width=0.6)
    text(c, b + w / 2, 0.75, "six single looks", INK)
