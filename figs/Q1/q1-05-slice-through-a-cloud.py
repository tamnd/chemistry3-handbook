"""Q1, Chapter 5, fig:hat-slice-through-a-cloud, the still picture of interactive/slice-through-a-cloud: cuts through three states of the third level."""

from _q1_05 import A0, FULL, INK, cut, mark, math, np, page, psi, text

from chb.figlib import figure

H = 2.35
HALF, K = 20.0, 2.05 / 20.0                                       # bohr, and cm for one bohr


def ring(c, at, r):
    c.path([(at[0] + K * r * math.cos(t), at[1] + K * r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 91)], color=INK, width=0.9, dash="dashed")


@figure("q1-05-slice-through-a-cloud", size=(FULL, H), kind="orbital",
        alt="Three square cuts. 3s: a small strong blue middle, an orange ring, a wide pale blue ring, with two dashed circles between them. 3p z: blue above and orange below near the nucleus, the other way round farther out, with a dashed circle "
            "and a dashed line across. 3d x z: four leaves in the corners, blue and orange in turn, with a dashed cross.")
def cuts(c):
    page(c, FULL, H)
    y = 3.75
    for k, (n, l, form, name) in enumerate(((3, 0, "s", "3s"), (3, 1, "pz", r"3p$_z$"), (3, 2, "dxz", r"3d$_{xz}$"))):
        at = (2.3 + 4.43 * k, y)
        f = lambda x, z, n=n, l=l, form=form: psi(n, l, form, x, 0 * x, z)
        cut(c, at, K, f, HALF, n=201, top=0.025 if l == 0 else None)
        if l == 0:
            for r in (4.5 - 1.5 * math.sqrt(3), 4.5 + 1.5 * math.sqrt(3)):
                assert abs(float(f(np.array([r]), np.array([0.0]))[0])) < 1e-6
                ring(c, at, r)
        else:
            c.segment((at[0] - 2.05, y), (at[0] + 2.05, y), color=INK, width=0.9, dash="dashed")
        if l == 1:
            ring(c, at, 6.0)
        if l == 2:
            c.segment((at[0], y - 2.05), (at[0], y + 2.05), color=INK, width=0.9, dash="dashed")
            for a, b in ((1, 1), (-1, -1), (1, -1), (-1, 1)):
                mark(c, at[0] + a * 0.63, y + b * 0.63, a * b > 0)
        if l == 1:
            for b in (1, -1):
                mark(c, at[0], y + b * 1.2, b < 0)
        if l == 0:
            mark(c, at[0], y, True)
            mark(c, at[0] + 0.45, y, False, size=0.1)
        text(c, at[0], 1.25, name, INK, size="normalsize")
    x0 = 11.16 + 2.05 - 500 / A0 * K
    c.segment((x0, 0.62), (11.16 + 2.05, 0.62), color=INK, width=1.6)
    text(c, x0, 0.62, "500 pm", INK, "left", gap=4)
