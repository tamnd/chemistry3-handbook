"""Q2, Chapter 11, fig:chg-fit. Points on four walls round methanol."""

from _q2_11 import BACK, FIELD, FULL, HYBRID, atoms, card, look, np, page, pi, sqrt, sticks, tint, words

from chb.figlib import figure


@figure("q2-11-fit-from-outside", size=(FULL, 2.6), kind="molecule-3d",
        alt="Left methanol with many small dots all round it on several shells. The dots touch no atom. Right two short columns: the true potential of nuclei and cloud at each dot, and "
            "the potential of charges on the atoms, with the words as equal as possible.")
def fig(c):
    page(c, FULL, 2.6)
    size = {"H": 1.2, "C": 1.5, "O": 1.4}
    a = atoms("methanol")
    places = np.array([p for _, p in a])
    middle, frame = np.array([0.7, 0, 0]), look(12, 14)
    n = 70
    k = np.arange(n) + 0.5
    t, f = np.arccos(1 - 2 * k / n), pi * (1 + sqrt(5)) * k
    ball = np.stack([np.cos(f) * np.sin(t), np.sin(f) * np.sin(t), np.cos(t)], axis=-1)
    at, scale = (3.6, 3.3), 0.92
    for j, s in enumerate((1.4, 1.6, 1.8, 2.0)):
        for i, (e, p) in enumerate(a):
            v = np.array(p) + s * size[e] * ball
            free_ = np.all([np.linalg.norm(v - q, axis=1) >= s * size[z] - 1e-6 for z, q in a], axis=0)
            for u in (v[free_] - middle) @ frame.T:
                if u[2] < 0.3:
                    c.circle((at[0] + scale * u[0], at[1] + scale * u[1]), 0.035, color=None, fill=tint(FIELD, 0.1 + 0.18 * j), layer=BACK)
    sticks(c, "methanol", at, scale, frame, middle, r=0.3, names=True, width=2.0)
    assert len(places) == 6
    card(c, 7.7, 4.4, 13.3, 5.9, ["true: nuclei and cloud", "potential at each point"], color=HYBRID)
    card(c, 7.7, 0.7, 13.3, 2.2, ["rule: one charge on each atom", "potential at the same points"], color=FIELD)
    c.arrow((10.5, 3.75), (10.5, 4.3), width=1.1)
    c.arrow((10.5, 2.85), (10.5, 2.3), width=1.1)
    words(c, 10.5, 3.3, "as equal as possible")
