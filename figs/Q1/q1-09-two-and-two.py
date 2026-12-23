"""Q1, Chapter 9, fig:nud-two-and-two. 2s, 2p, their sum and their difference: along z and as clouds in the plane through the nucleus."""

from _q1_09 import FULL, INK, MINUS, PLUS, frame, math, np, page, signs, text

from chb.figlib import figure

H = 3.05
R, N = 10.0, 1100
S = lambda z, r: (2 - r) * np.exp(-r / 2) / (4 * math.sqrt(2 * math.pi))
P = lambda z, r: z * np.exp(-r / 2) / (4 * math.sqrt(2 * math.pi))
STATES = ((S, "2s"), (P, "2p"), (lambda z, r: (S(z, r) + P(z, r)) / math.sqrt(2), "sum"), (lambda z, r: (S(z, r) - P(z, r)) / math.sqrt(2), "difference"))


def middle(g):
    """The average of z in the state g, by a sum over a net in r and in the cosine of the angle."""
    r, u = np.meshgrid(np.linspace(0.02, 40, 2000), np.linspace(-0.995, 0.995, 200))
    w = g(r * u, r) ** 2 * r * r
    return float((w * r * u).sum() / w.sum())


assert [round(middle(g), 1) + 0 for g, _ in STATES] == [0, 0, -3, 3]


@figure("q1-09-two-and-two", size=(FULL, H), kind="three-views",
        alt="Four columns: 2s, 2p, sum and difference. The upper row has the function along z. 2s is a sharp blue tip with an orange dip on both sides, 2p is orange on the left and blue on the right. The sum has a large orange hill on the left, the difference has it on the right. "
            "The lower row has clouds of dots in the same two colours: 2s is round, 2p has two halves, the sum leans to the left and the difference to the right.")
def mixtures(c):
    page(c, FULL, H)
    rng = np.random.default_rng(4)
    for i, (g, name) in enumerate(STATES):
        x0 = 0.2 + 3.35 * i
        f = frame(c, (-R, R), (-0.115, 0.215), (x0, 4.9, x0 + 3.05, 7.45))
        c.segment(f(-R, 0), f(R, 0), color=INK, width=0.6)
        signs(c, f, lambda z, g=g: float(g(z, abs(z))), -R, R, 401, 1.4)
        q = rng.uniform(-R, R, (2, 400000))
        r = np.hypot(*q)
        v = g(q[0], r)
        w = v * v
        keep = np.nonzero((r < R) & (rng.uniform(0, 1, w.size) * 0.0135 < w))[0][:N]
        assert len(keep) == N
        k = 3.05 / (2 * R)
        for a, b, s in zip(q[0][keep], q[1][keep], v[keep]):
            c.circle((x0 + 1.525 + k * a, 2.75 + k * b), 0.022, n=8, color=None, fill=PLUS if s > 0 else MINUS)
        c.circle((x0 + 1.525, 2.75), 0.065, n=20, color="#FFFFFF", width=0.5, fill=INK)
        text(c, x0 + 1.525, 0.45, name)
