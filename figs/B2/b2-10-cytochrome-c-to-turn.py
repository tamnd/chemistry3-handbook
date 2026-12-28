"""B2, Chapter 10, fig:rsp-cytochrome-turn. Cytochrome c as a thread with its haem, from 1HRC."""

from _b2_10 import GREY, IRON, OXYGEN, np, page, say, tint
from _b2_10_space import bonds, cytochrome
from chb.figlib import FULL, figure

H = 3.3


@figure("b2-10-cytochrome-c-to-turn", size=(FULL, H), kind="molecule-3d",
        alt="A grey thread of 104 pieces winds into a ball. In it stands the haem, drawn in brown with the iron in its middle. One edge of the haem "
            "comes close to the front of the ball, and a circle marks it.")
def draw(c):
    page(c, FULL, H)
    atoms, chain = cytochrome(25.0, -60.0)
    s = 0.235
    mid = (chain.max(0) + chain.min(0)) / 2
    X, Y = 5.0, 4.2
    put = lambda q: (X + s * (q[0] - mid[0]), Y + s * (q[1] - mid[1]))
    things = []
    n = len(chain)
    smooth = []
    for i in range(n - 1):
        a, b = chain[max(0, i - 1)], chain[min(n - 1, i + 2)]
        for t in (0, 0.25, 0.5, 0.75):
            p, q = chain[i], chain[i + 1]
            smooth.append(0.5 * (2 * p + (q - a) * t + (2 * a - 5 * p + 4 * q - b) * t * t + (3 * p - a - 3 * q + b) * t**3))
    smooth.append(chain[-1])
    for k in range(0, len(smooth) - 1, 2):
        piece = smooth[max(0, k - 1):k + 4]
        z = float(np.mean([p[2] for p in piece]))
        things.append((z, [put(p) for p in piece], None, tint(GREY, min(0.75, max(0.05, 0.42 - z / 40))), 3.4))
    for a, b in bonds(atoms):
        if a[0] == "HEC":
            p, q = atoms[a][1], atoms[b][1]
            things.append(((p[2] + q[2]) / 2, put(p), put(q), "#B45309", 2.4))
    fe = atoms["HEC", "FE"][1]
    things.append((fe[2] + 0.5, put(fe), None, IRON, 0.2))
    for z, p, q, col, w in sorted(things, key=lambda t: t[0]):
        if isinstance(p, list):
            c.path(p, color=col, width=w)
        elif q:
            c.segment(p, q, color=col, width=w)
        else:
            c.circle(p, w, fill=col, color="white", width=0.6)
    say(c, 9.6, 6.4, "the thread:", "right", GREY)
    say(c, 9.6, 5.95, "104 amino acids", "right")
    say(c, 9.6, 4.6, "the haem", "right", "#B45309")
    say(c, 9.6, 4.15, "with its iron", "right")
    edge = put(atoms["HEC", "CBC"][1])
    c.circle(edge, 0.33, color=OXYGEN, width=1.6)
    say(c, 1.5, 6.6, "the bare edge", color=OXYGEN)
    c.segment((1.6, 6.35), (edge[0] - 0.1, edge[1] + 0.32), color=OXYGEN, width=0.9)
    say(c, 9.6, 2.8, "from end to end", "right")
    say(c, 9.6, 2.35, "34 Å at the longest", "right")
    c.segment((X - 17 * s, 0.35), (X - 17 * s + 10 * s, 0.35), width=1.4)
    say(c, X - 17 * s + 10 * s + 0.2, 0.35, "10 Å", "right")
