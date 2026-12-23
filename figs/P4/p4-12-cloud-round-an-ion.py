"""P4, Chapter 12, fig:cro-cloud. Ions round one plus ion in a salt solution of 0.1 mol/L: one moment, and a hundred moments laid
over each other. Drawn by chance with the theory of Debye and Hueckel in a slab 1.5 nm thick, with a fixed seed."""

from _p4_12 import FULL, MINUS, NA, PLUS, RC, UNDER, ball, ion, math, np, page

from chb.figlib import figure

SALT = 0.1
EACH = SALT * NA / 1e24                              # ions of one sign in a cubic nanometre
KAPPA = math.sqrt(8 * math.pi * RC * EACH)           # per nm
NEAREST = 0.4                                        # nm
WX, WY, DEEP = 6.2, 5.6, 1.5                         # nm
assert abs(1 / KAPPA - 0.96) < 0.01
K = 5.5 / WX


def moment(rng):
    """The places (x, y, sign) of the other ions in one moment."""
    out = []
    for z in (1, -1):
        for _ in range(rng.poisson(EACH * WX * WY * DEEP * 6)):
            x, y, d = rng.uniform(-WX / 2, WX / 2), rng.uniform(-WY / 2, WY / 2), rng.uniform(-DEEP / 2, DEEP / 2)
            r = math.sqrt(x * x + y * y + d * d)
            if r < NEAREST:
                continue
            phi = RC / r * math.exp(-KAPPA * (r - NEAREST)) / (1 + KAPPA * NEAREST)
            if rng.uniform(0, 6) < math.exp(-z * phi):
                out.append((x, y, z))
    return out


@figure("p4-12-cloud-round-an-ion", size=(FULL, 2.6), kind="particles",
        alt="Two squares with a plus ion in the middle. On the left, one moment: a few plus and minus ions stand about without a visible order. On the right, "
            "a hundred moments laid over each other: small dots everywhere, and close to the middle more of them are blue, that is minus.")
def cloud(c):
    page(c, FULL, 2.6)
    rng = np.random.default_rng(7)
    many = [moment(rng) for _ in range(100)]
    one = next(m for m in many if 5 <= len(m) <= 8 and all(math.hypot(x, y) > 0.7 for x, y, _ in m))
    count = lambda sets, reach: [sum(z == s and math.hypot(x, y) < reach for m in sets for x, y, z in m) for s in (-1, 1)]  # noqa: E731
    law = np.random.default_rng(1)
    long = count([moment(law) for _ in range(4000)], 1.0)      # what the theory gives in the long run, for a hundred moments
    assert all(abs(n - m / 40) < 6 for n, m in zip(count(many, 1.0), long, strict=True)) and long[0] > 1.5 * long[1]
    for x0, words, sets, r in ((3.1, "one moment", [one], 0.24), (10.3, "a hundred moments", many, 0.045)):
        y0 = 2.95
        c.text((x0, 6.2), words)
        c.rounded_rect(x0 - K * WX / 2 - 0.1, y0 - K * WY / 2 - 0.1, x0 + K * WX / 2 + 0.1, y0 + K * WY / 2 + 0.1, 0.1, color="muted", width=0.7, layer=UNDER)
        for m in sets:
            for x, y, z in m:
                p = (x0 + K * x * 0.94, y0 + K * y * 0.94)
                if len(sets) == 1:
                    ion(c, *p, "+" if z > 0 else "-", r)
                else:
                    c.circle(p, r, n=16, color=PLUS if z > 0 else MINUS, fill=PLUS if z > 0 else MINUS, width=0.3)
        ion(c, x0, y0, "+", 0.34)
    ball(c, 6.7, 3.6, "", MINUS, 0.09, k=0.0)
    c.text((6.7, 3.25), "minus", size="footnotesize", color=MINUS)
    c.circle((6.7, 2.55), 0.09, color=PLUS, fill=PLUS, width=0.9)
    c.text((6.7, 2.2), "plus", size="footnotesize", color=PLUS)
