"""Q1, Chapter 5, fig:hat-check-nodes. Three cuts through states of hydrogen, on one scale, without their names."""

from _q1_05 import A0, FULL, INK, cut, mark, math, np, page, psi, text

from chb.figlib import figure

H = 2.35
HALF, K = 18.0, 2.05 / 18.0


@figure("q1-05-check-nodes", size=(FULL, H), kind="orbital",
        alt="Three square cuts on one scale. A: a small blue middle, one dashed circle, and an orange ring around it. B: a dashed circle and a dashed line upright through the nucleus, blue and orange on the two sides. C: two dashed lines that cross "
            "at the nucleus, with blue above and below and orange at the sides.")
def cuts(c):
    page(c, FULL, H)
    y = 3.75
    for k, (n, l, form, name) in enumerate(((2, 0, "s", "A"), (3, 1, "px", "B"), (3, 2, "dz2", "C"))):
        at = (2.3 + 4.43 * k, y)
        f = lambda x, z, n=n, l=l, form=form: psi(n, l, form, x, 0 * x, z)
        cut(c, at, K, f, HALF, n=201, top=0.05 if l == 0 else None)
        if l < 2:
            r = 2.0 if l == 0 else 6.0
            assert abs(float(f(np.array([r]), np.array([0.0]))[0])) < 1e-6
            c.path([(at[0] + K * r * math.cos(t), y + K * r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 91)], color=INK, width=0.9, dash="dashed")
        if l == 1:
            c.segment((at[0], y - 2.05), (at[0], y + 2.05), color=INK, width=0.9, dash="dashed")
            for s in (1, -1):
                mark(c, at[0] + 1.35 * s, y, s < 0)
        if l == 2:
            h = 2.05 / math.sqrt(2)                               # z = x/sqrt(2) on the cones
            for s in (1, -1):
                c.segment((at[0] - 2.05, y - s * h), (at[0] + 2.05, y + s * h), color=INK, width=0.9, dash="dashed")
                mark(c, at[0], y + s * 0.98, True)
                mark(c, at[0] + s * 0.9, y, False)
        if l == 0:
            mark(c, *at, True, size=0.1)
            mark(c, at[0] + 0.45, y, False, size=0.1)
        text(c, at[0], 1.25, name, INK, size="normalsize")
    x0 = 11.16 + 2.05 - 500 / A0 * K
    c.segment((x0, 0.62), (11.16 + 2.05, 0.62), color=INK, width=1.6)
    text(c, x0, 0.62, "500 pm", INK, "left", gap=4)
