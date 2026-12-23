"""P4, Chapter 8, fig:pas-those-that-come-back. Computed walkers that start at the top with friction, and the share that counts."""

from _p4_08 import BACK, FULL, INK, SMALL, WAY, dots, frame, math, np, page, text

from chb.figlib import figure

H = 2.75
SHARE = {0.1: 0.951, 0.5: 0.781, 1.0: 0.620, 2.0: 0.412, 4.0: 0.229}       # 60,000 walkers each, once with this program and a step of 0.005
LONG, STEP, FRICTION = 6.0, 0.01, 1.0


def kramers(g):
    return math.sqrt(1 + g * g / 4) - g / 2


assert all(abs(kramers(g) - k) < 0.01 for g, k in SHARE.items())


def ways(n, seed):
    """n walkers on the hill -x^2/2 (mass, kT and curvature are one), started at the top to the right."""
    rng = np.random.default_rng(seed)
    x, v = np.zeros(n), np.sqrt(-2 * np.log(rng.random(n)))
    keep, noise = math.exp(-FRICTION * STEP), math.sqrt(1 - math.exp(-2 * FRICTION * STEP))
    out = [x.copy()]
    for _ in range(int(LONG / STEP)):
        v += 0.5 * STEP * x
        x += 0.5 * STEP * v
        v = keep * v + noise * rng.standard_normal(n)
        x += 0.5 * STEP * v
        v += 0.5 * STEP * x
        out.append(x.copy())
    return np.array(out).T


def seven():
    for seed in range(200):
        w = ways(7, seed)
        lost = (w[:, -1] < -2.5).sum()
        if lost == 2 and (w[:, -1] > 2.5).sum() == 5 and all(p.max() > 0.35 for p in w if p[-1] < 0):
            return w
    raise ValueError("no seed gives two of seven")


@figure("p4-08-those-that-come-back", size=(FULL, H), kind="graph",
        alt="Left, the place of seven walkers against the time. All start at the top and go to the right. Five go on, and two turn round and end on the left. Right, the share kappa against the friction: "
            "0.95 at 0.1, 0.78 at 0.5, 0.62 at 1, 0.41 at 2 and 0.23 at 4, with a line through the dots.")
def back(c):
    page(c, FULL, H)
    f = frame(c, (0, 5), (-4, 4), (1.1, 1.0, 6.0, 6.2))
    f.axes("", "", "", "", xticks=(), yticks=(), over=0.15)
    c.segment(f(0, 0), f(5, 0), color="muted", width=0.8, dash="dashed")
    t = np.arange(int(LONG / STEP) + 1) * STEP
    for p in seven():
        out = np.argmax(np.abs(p) > 3.9) or len(p)
        c.path([f(a, b) for a, b in zip(t[:min(out, 500):4], p[:min(out, 500):4], strict=True)], color=BACK if p[-1] < 0 else WAY, width=1.2)
    text(c, 3.6, 0.6, "time", INK)
    text(c, 1.0, f(0, 0)[1], "top", INK, "left", gap=0)
    text(c, 1.0, f(0, 3.3)[1], "right", WAY, "left", gap=0)
    text(c, 1.0, f(0, -3.3)[1], "left", BACK, "left", gap=0)
    g = frame(c, (0, 4.4), (0, 1.05), (8.1, 1.05, 12.6, 6.2))
    g.axes("", r"\kappa", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), over=0.2)
    g.curve(kramers, 0, 4.4, color="muted", width=1.4)
    dots(c, g, SHARE, SHARE.values(), INK, 2.2)
    text(c, 10.35, 0.25, "friction", INK)
    c.text(g(1.0, 0.62), "as strong as the hill", pos="right", gap=8, size=SMALL, color=INK)
