"""M1, Chapter 12, fig:rop-three-views. Polylactide as a cup, as chains and as the unit between brackets."""

from _m1_12 import FULL, GREY, W, brackets, chain, figure, lines, math, page, panel, piece, tint, walk, words


@figure("m1-12-three-views-polylactide", size=(FULL, 2.15), kind="three-views",
        alt="Three panels. Left: a clear cup with a green leaf on it. Middle: three bent chains of balls. Right: the repeat unit of polylactide between brackets, with an oxygen atom, a carbon atom with a methyl group, and a C=O group.")
def f(c):
    page(c, FULL, 2.15)
    cut = (0.1, 4.0, 8.6, W - 0.1)
    for k, t in enumerate(("what you see", "what you imagine", "what you write")):
        panel(c, cut[k] + (0.08 if k else 0), 0.1, cut[k + 1] - 0.08, 4.75, k=0.95)
        words(c, (cut[k] + cut[k + 1]) / 2, 5.05, r"\textbf{" + t + "}")
    x = 2.05
    c.polygon([(x - 0.75, 1.1), (x + 0.75, 1.1), (x + 1.1, 4.1), (x - 1.1, 4.1)], fill=tint("#0EA5E9", 0.88), color="#0369A1", width=1.1)
    c.rounded_rect(x - 1.2, 4.05, x + 1.2, 4.27, 0.1, fill=tint("#0EA5E9", 0.75), color="#0369A1", width=1.1)
    c.segment((x - 0.72, 3.7), (x - 0.5, 1.6), color="white", width=2.6)
    c.path([(x + 0.42 * math.sin(math.pi * k / 20) * s, 2.0 + 0.065 * k) for s, ks in ((-1, range(21)), (1, range(20, -1, -1))) for k in ks], color="#15803D", width=1.2, fill=tint("#15803D", 0.55), closed=True)
    c.segment((x, 1.75), (x, 2.95), color="#15803D", width=1.0)
    words(c, x, 0.55, "a clear cup", GREY)
    for y, s in ((3.85, 4), (2.75, 11), (1.65, 5)):
        chain(c, walk(13, (4.45, y), 0.29, 30, seed=s, toward=0), r=0.1)
    lines(c, 6.3, 0.62, ["one ball is one unit"], GREY)
    _, at = piece(c, ["O", "CM", "CO"], 9.45, 2.3, bond=0.8)
    a, b = at(-1), at(3)
    brackets(c, (a[0] + at(0)[0]) / 2 - 0.05, 1.15, (b[0] + at(2)[0]) / 2 + 0.05, 4.05)
    words(c, 11.0, 0.5, "one unit, half of a ring", GREY)
