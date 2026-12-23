"""P4, Chapter 8, fig:pas-problem-ring-closing. Chains that close to rings of five and of eight atoms."""

from _p4_08 import FORMED, FULL, INK, PASS, SMALL, math, np, page, text

from chb.figlib import figure

H = 2.8


def atoms(c, pts):
    for p in pts:
        c.circle(tuple(p), 0.14, n=30, color=INK, fill="#CBD5E1", width=1.0)


@figure("p4-08-problem-ring-closing", size=(FULL, H), kind="drawing",
        alt="Two rows. Top, a chain of five atoms with four marked bonds, and the ring of five that it makes, with one dashed bond. Below, a chain of eight atoms with seven marked bonds, and the ring of eight.")
def rings_close(c):
    page(c, FULL, H)
    for n, y, r in ((5, 5.4, 0.85), (8, 2.0, 1.2)):
        e = 0.95
        chain = [np.array([0.5 + i * e, y + (0.27 if i % 2 else -0.27)]) for i in range(n)]
        for p, q in zip(chain[:-1], chain[1:], strict=True):
            c.segment(tuple(p), tuple(q), color=PASS, width=2.6)
        atoms(c, chain)
        c.arrow((8.0, y), (8.9, y), color=INK, width=1.2)
        at = [np.array([11.2 + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))]) for a in (270 + 180 / n + 360 * i / n for i in range(n))]
        for p, q in zip(at[:-1], at[1:], strict=True):
            c.segment(tuple(p), tuple(q), color=INK, width=1.6)
        c.segment(tuple(at[-1]), tuple(at[0]), color=FORMED, width=1.8, dash="dashed")
        atoms(c, at)
        text(c, 0.35, y + 1.0, f"{n} atoms, {n - 1} bonds that turn", PASS, "right", gap=0, size=SMALL)
