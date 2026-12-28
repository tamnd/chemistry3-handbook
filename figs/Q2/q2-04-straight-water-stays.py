"""Q2, Chapter 4, fig:min-straight-water. Straight water at the start and at the end of its walk, and the motion that leads down."""
from _q2_04 import BAD, FULL, HYBRID, figure, lines, np, page, rows, walk, water


@figure("q2-04-straight-water-stays", size=(FULL, 2.0), kind="drawing",
        alt="Left, a straight water molecule at the start with two short red arrows along the bonds, towards the oxygen atom. Right, the straight molecule at the end without a force. Two blue arrows show the way down: both hydrogen atoms go up and the oxygen atom goes down a little.")
def drawing(c):
    page(c, FULL, 2.0)
    w = walk("water-straight")
    assert len(w) == 4 and np.abs(w[0]["g"][:, 1:]).max() < 1e-6
    s = 0.0225
    water(c, (3.3, 3.0), w[0]["xyz"], scale=s, forces=-w[0]["g"], k=22, push=0.05)
    q = water(c, (10.1, 3.0), w[-1]["xyz"], scale=s)
    m = [r for r in rows("Q2", "walks", "extract", "motions.csv") if r["shape"] == "water-straight" and r["wave"] == "1"]
    v = np.array([[float(r[k]) for k in "xyz"] for r in m])
    assert np.abs(v[:, 0]).max() < 1e-3 and np.linalg.norm(v[1]) > 5 * np.linalg.norm(v[0])
    n = np.linalg.norm(v[1])
    for p, size, r, sign in ((q[1], 1.15, 0.29, 1), (q[2], 1.15, 0.29, 1), (q[0], 1.15 * np.linalg.norm(v[0]) / n + 0.25, 0.38, -1)):
        c.arrow(p + (0, sign * r), p + (0, sign * (r + size)), color=HYBRID, width=1.8)
    lines(c, 3.3, 4.65, "start: forces along the bonds only", color=BAD)
    lines(c, 10.1, 4.75, "the way down, and nothing pushes there", color=HYBRID)
    lines(c, 3.3, 0.85, "bonds 95.0 pm, 180°", "largest slope 0.031 $E_\\mathrm{h}$/bohr", color="muted")
    lines(c, 10.1, 0.85, "bonds 92.5 pm, 180°", "largest slope 0.000", color="muted")
