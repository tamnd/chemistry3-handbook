"""Q2, Chapter 8, fig:sur-hole-of-a-molecule. Ethanol, its nine balls, and the wall that is left. Still twin of hole-of-a-molecule."""
from _q2_08 import FULL, INK, SEA, el, figure, lines, np, page, sea, structure

from chb.figlib.models import mo, view

RADIUS = {"H": 1.20, "O": 1.52, "C": 1.85}          # the model SMD in water, in angstroms
INKS = {"H": "#6B7280", "O": "#BE123C", "C": "#111827"}


def sphere(n):
    """n points spread evenly on a ball of radius 1."""
    i = np.arange(n) + 0.5
    z, t = 1 - 2 * i / n, np.pi * (1 + 5 ** 0.5) * i
    s = np.sqrt(1 - z * z)
    return np.stack([s * np.cos(t), s * np.sin(t), z], axis=1)


@figure("q2-08-hole-of-a-molecule", size=(FULL, 2.9), kind="molecule-3d",
        alt="Left, nine circles that overlap around the nuclei of ethanol: two of 185 pm for carbon, one of 152 pm for oxygen and six of 120 pm for hydrogen, with the balls and sticks of the molecule inside. Right, the wall that is left, as dots on a white hole in an even blue body: black dots over carbon, red ones over oxygen, grey ones over hydrogen.")
def chart(c):
    page(c, FULL, 2.9)
    mol, xyz = mo.solid(structure("structures/ethanol.yaml"))
    q = view(np.array(xyz), 20, 15)
    s = [a.symbol for a in mol.atoms]
    r = np.array([RADIUS[a] for a in s])
    q = q - np.append((np.max(q[:, :2] + r[:, None], axis=0) + np.min(q[:, :2] - r[:, None], axis=0)) / 2, 0)
    k = 0.88
    left, right, y = 3.3, 10.0, 4.0
    sea(c, 6.75, 0.95, 13.3, 7.05)
    order = np.argsort(q[:, 2])
    for i in order:
        c.circle((left + k * q[i, 0], y + k * q[i, 1]), k * r[i], color=INKS[s[i]], width=0.8)
        c.circle((right + k * q[i, 0], y + k * q[i, 1]), k * r[i] + 0.03, color=SEA, fill=SEA, width=0.5)
    for i in order:
        c.circle((right + k * q[i, 0], y + k * q[i, 1]), k * r[i], color=None, fill="white")
    for b in mol.bonds:
        c.segment((left + k * q[b.a, 0], y + k * q[b.a, 1]), (left + k * q[b.b, 0], y + k * q[b.b, 1]), color="muted", width=1.8)
    for i in order:
        c.circle((left + k * q[i, 0], y + k * q[i, 1]), 0.12 if s[i] == "H" else 0.19, color=INKS[s[i]], fill="white" if s[i] == "H" else el.colour(s[i]), width=0.8)
    for i in range(len(s)):
        for p in q[i] + r[i] * sphere(200):
            if p[2] <= q[i, 2]:
                continue
            d = (q[:, 0] - p[0]) ** 2 + (q[:, 1] - p[1]) ** 2
            front = q[:, 2] + np.sqrt(np.maximum(r ** 2 - d, 0))
            if not any(d[j] < r[j] ** 2 and front[j] > p[2] + 1e-9 for j in range(len(s)) if j != i):
                c.point((right + k * p[0], y + k * p[1]), color=INKS[s[i]], r=0.75)
    lines(c, left, 0.45, "nine balls")
    lines(c, right, 0.45, "one hole, and the smooth body outside")
    c.path([(0.3, 1.15), (0.3, 1.0), (0.3 + 2 * k, 1.0), (0.3 + 2 * k, 1.15)], color=INK, width=1.0)
    lines(c, 0.3 + k, 0.6, "200 pm", size="footnotesize")
