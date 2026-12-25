"""F7, Chapter 11, fig:oct-three-views. A violet solution, one titanium ion with six water molecules, and the two rows of d clouds."""


import numpy as np
from _f7_11 import DARK, NAME, SIX, VIOLET, act, d_cloud, page, paint, spot3, sticks

from chb.figlib import FULL, figure


def water(c, v, p):
    """A water molecule with its oxygen atom at p, and its two hydrogen atoms outside."""
    n = np.asarray(p, float)
    t = np.array(act(((0, 0, 1), (1, 0, 0), (0, 1, 0)), p), float)
    out = []
    for place, r, fill in ((n, 0.2, "#DC2626"), (1.24 * n + 0.2 * t, 0.12, "white"), (1.24 * n - 0.2 * t, 0.12, "white")):
        q, z = spot3(place, v)
        out.append((z, lambda q=q, r=r, fill=fill: c.circle(q, r * v[2], fill=fill, color=DARK, width=0.8)))
    return out


@figure("f7-11-three-views-violet-solution", size=(FULL, 2.6), kind="three-views",
        alt="Three views of one ion. What you see: a closed flask with a violet solution. What the particles do: a titanium ion in the middle and six water molecules round it, each with its red oxygen atom toward the ion. What the symbols say: two levels, z squared and x squared minus y squared above, and xy, xz and yz below, with one electron.")
def views(c):
    page(c, FULL, 2.6)
    for x, words in ((2.0, "what you see"), (6.4, "what the particles do"), (11.0, "what the symbols say")):
        c.text((x, 6.25), words)
    c.path([(1.2, 1.35), (0.72, 0.95), (3.28, 0.95), (2.8, 1.35)], color=None, fill="white")
    a = [(0.75, 0.85), (3.25, 0.85), (2.62, 2.75), (1.38, 2.75)]
    c.path(a, closed=True, color=None, fill="#B79BE8")
    c.path([(1.75, 5.05), (1.75, 3.9), (0.72, 0.85), (3.28, 0.85), (2.25, 3.9), (2.25, 5.05)], color=DARK, width=1.4)
    c.path([(1.79, 4.75), (2.21, 4.75), (2.29, 5.4), (1.71, 5.4)], closed=True, color=DARK, fill="#D6B98C", width=1.0)
    c.segment((1.38, 2.75), (2.62, 2.75), color=VIOLET, width=1.0)
    v = (24, 20, 1.45, (6.4, 3.2))
    paint(sticks(c, v, metal=False) + [q for p in SIX for q in water(c, v, p)] + [(0, lambda: c.circle(v[3], 0.36, fill="#94A3B8", color=DARK, width=1.0))])
    c.label(v[3], r"\mathrm{Ti}", pos="center", size="small", color="white")
    for names, y, x0 in ((("z2", "x2"), 4.75, 10.35), (("xy", "xz", "yz"), 2.1, 9.7)):
        for k, n in enumerate(names):
            at = (x0 + 1.35 * k, y)
            paint(d_cloud(c, (24, 20, 1.0, at), n, 0.56, size=None))
            c.segment((at[0] - 0.5, y - 0.72), (at[0] + 0.5, y - 0.72), color=DARK, width=1.8)
            c.label((at[0], y - (1.05 if y > 3 else 1.35)), NAME[n], pos="center", size="small")
    c.arrow((9.7, 1.02), (9.7, 1.72), color=DARK, width=1.2)
    c.label((13.35, 4.03), r"\mathrm{e_g}", pos="left", gap=0)
    c.label((13.45, 1.38), r"\mathrm{t_{2g}}", pos="left", gap=0)
