"""Q2, Chapter 11, fig:chg-difference. Methanol minus its round free atoms, in the plane of the heavy atoms."""

from _q2_11 import BACK, FIELD, FULL, GREY, HYBRID, MARK, SMALL, atoms, finer, np, page, plane, rect, round_atoms, spots, tint, words

from chb.figlib import figure


@figure("q2-11-difference-cloud", size=(FULL, 2.5), kind="graph",
        alt="A map with blue and orange fields round the atoms of methanol. Blue, where density was gained, lies between carbon and oxygen, on the bonds to hydrogen and beside the "
            "oxygen atom. Orange fields lie behind the atoms.")
def fig(c):
    page(c, FULL, 2.5)
    x, y, d = plane()
    p = np.stack([*np.meshgrid(x, y), np.zeros(d.shape)], axis=-1)
    x, y, g = finer(x, y, d - round_atoms("methanol", p).sum(axis=0))
    scale, at = 1.2, (4.0, 2.95)
    a, b = (x > -2.05) & (x < 3.25), (y > -2.0) & (y < 2.15)
    x, y, g = x[a], y[b], g[np.ix_(b, a)]
    top = 0.08
    for v, k in ((0.005, 0.85), (0.02, 0.65), (0.05, 0.42)):
        for sign, color in ((1, HYBRID), (-1, FIELD)):
            spots(c, x, y, sign * g - v, tint(color, k), at, scale, back=tint(color, k + 0.2) if k < 0.8 else "white", layer=BACK)
    spot = [(at[0] + scale * q[0], at[1] + scale * q[1]) for _, q in atoms("methanol")]
    for (s, q), u in zip(atoms("methanol"), spot):
        if abs(q[2]) < 0.1:
            c.circle(u, 0.05, color=None, fill="ink", layer=MARK)
            words(c, u[0] + 0.12, u[1] + 0.02, s, pos="right", gap=0)
    rect(c, at[0] + scale * x[0], at[1] + scale * y[0], at[0] + scale * x[-1], at[1] + scale * y[-1], color=GREY, width=0.6)
    words(c, 8.4, 5.2, "electrons in a cube of 53 pm", pos="right", gap=0, size=SMALL)
    for i, (color, k, s) in enumerate(((HYBRID, 0.42, "more than 0.05 gained"), (HYBRID, 0.65, "0.02 to 0.05"), (HYBRID, 0.85, "0.005 to 0.02"), (None, 0, "less than 0.005 either way"),
                                       (FIELD, 0.85, "0.005 to 0.02"), (FIELD, 0.65, "0.02 to 0.05"), (FIELD, 0.42, "more than 0.05 lost"))):
        v = 4.45 - 0.58 * i
        rect(c, 8.4, v - 0.18, 8.95, v + 0.18, color=GREY, fill=color, k=k, width=0.5)
        words(c, 9.15, v, s, pos="right", gap=0)
