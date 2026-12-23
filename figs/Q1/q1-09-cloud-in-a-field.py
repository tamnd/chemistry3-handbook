"""Q1, Chapter 9, fig:nud-cloud. The cloud of hydrogen without a field and in a field of a twentieth, with 1500 dots each."""

from _q1_09 import FIELD, FULL, INK, SQUARE, math, page, random, text

from chb.figlib import figure

H = 2.7
F, N, R = 0.05, 1500, 4.0
SCALE = 0.68


def dots(field, seed):
    """Places (z, x) of the electron in bohr, drawn from the square of (1 - F z (1 + r/2)) exp(-r), eq:nud-new-cloud."""
    r, out = random.Random(seed), []
    while len(out) < N:
        d = -0.5 * math.log((1 - r.random()) * (1 - r.random()) * (1 - r.random()))
        u, a = 2 * r.random() - 1, 2 * math.pi * r.random()
        z, x = d * u, d * math.sqrt(1 - u * u) * math.cos(a)
        w = (1 - field * z * (1 + d / 2)) ** 2
        if r.random() * 4 < w:
            out.append((z, x))
    return out


OLD, NEW = dots(0, 3), dots(F, 3)
MOVE = 4.5 * F
assert abs(sum(z for z, _ in OLD) / N) < 0.06 and abs(sum(z for z, _ in NEW) / N + MOVE) < 0.07


@figure("q1-09-cloud-in-a-field", size=(FULL, H), kind="three-views",
        alt="Two clouds of dots around a nucleus. Left, without a field, the cloud is round. Right, with a field that points to the right, the cloud is a little thicker and wider on the left, and its middle, marked by a line, lies left of the nucleus.")
def cloud(c):
    page(c, FULL, H)
    for x0, pts, words in ((3.35, OLD, "no field"), (10.1, NEW, "in a field")):
        for z, x in pts:
            if math.hypot(z, x) < R:
                c.circle((x0 + SCALE * z, 3.55 + SCALE * x), 0.026, n=8, color=None, fill=SQUARE)
        c.circle((x0, 3.55), 0.1, n=24, color="#FFFFFF", width=0.8, fill=INK)
        text(c, x0, 0.4, words)
    m = 10.1 - SCALE * MOVE
    c.segment((m, 3.05), (m, 4.05), color=INK, width=1.1)
    c.segment((10.1, 3.05), (10.1, 3.4), color=INK, width=0.8)
    c.arrow((8.9, 6.4), (11.3, 6.4), color=FIELD, width=1.8)
    text(c, 11.35, 6.4, r"$\mathcal{E}$", INK, "right", gap=2)
    text(c, 8.2, 1.15, "the middle", INK)
    c.segment((8.75, 1.35), (m - 0.03, 3.0), color=INK, width=0.6)
