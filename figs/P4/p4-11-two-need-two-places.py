"""P4, Chapter 11, fig:hel-two-need-two-places. 36 places with little A, as much as fits, and a lot. The pairs are marked."""

from _p4_11 import FULL, HIDDEN, neighbours, np, page, tray

from chb.figlib import figure

PANELS = (("little A", 0.2), ("as much A as fits", 2.0), ("a lot of A", 32.0))
B, STEP = 1.0, 0.64


def surface(a):
    """36 places with the shares of eq:hel-two-on-one. Of 200 throws the one with the usual number of pairs."""
    na, nb = round(36 * a / (1 + a + B)), round(36 * B / (1 + a + B))
    rng, out = np.random.default_rng(5), []
    for _ in range(201):
        s = np.array(list("A" * na + "B" * nb + "." * (36 - na - nb)))
        rng.shuffle(s)
        rows = ["".join(s[6 * j: 6 * j + 6]) for j in range(6)]
        out.append((len(neighbours(rows)), rows))
    return sorted(out)[100][1]


SHOWN = [surface(a) for _, a in PANELS]
PAIRS = [len(neighbours(rows)) for rows in SHOWN]
assert PAIRS[1] > 2 * max(PAIRS[0], PAIRS[2])


@figure("p4-11-two-need-two-places", size=(FULL, 2.25), kind="particles",
        alt="Three pieces of a surface with 36 places. Left, three A among many B. Middle, about twice as many A as B, and many marks between "
            "neighbours. Right, nearly all places have an A, and only one has a B. The pairs under the pictures are few, many, few.")
def three(c):
    page(c, FULL, 2.25)
    for i, ((words, _), rows, n) in enumerate(zip(PANELS, SHOWN, PAIRS, strict=True)):
        x0, y0 = 0.1 + 4.7 * i, 4.85
        tray(c, x0, y0, rows, STEP)
        for (a, b), (p, q) in neighbours(rows):
            m = (x0 + ((a + p) / 2 + 0.5) * STEP, y0 - ((b + q) / 2 + 0.5) * STEP)
            u = (0.17, 0) if b == q else (0, 0.17)
            c.segment((m[0] - u[0], m[1] - u[1]), (m[0] + u[0], m[1] + u[1]), color=HIDDEN, width=3.0)
        c.text((x0 + 1.92, 5.3), words, pos="center")
        c.text((x0 + 1.92, 0.5), f"{n} pairs", pos="center", color=HIDDEN)
