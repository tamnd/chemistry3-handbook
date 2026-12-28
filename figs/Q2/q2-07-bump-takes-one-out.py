"""Q2, Chapter 7, fig:cnf-bump. Two shapes of pentane from bonds of 1.53 angstroms and angles of 109.5 degrees, with balls of 1.7 angstroms around the two end carbons."""
from _q2_07 import FULL, GREY, WARN, XTB, chain, far, figure, flat, molecule, page, tint, words


@figure("q2-07-bump-takes-one-out", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two chains of five carbon atoms, each with its two ends at the foot of the picture and a large circle around each end. In the chain plus plus the ends are 3.53 angstroms apart and the circles only just touch. In the chain plus minus they are 2.50 angstroms apart and the circles overlap by much.")
def bump(c):
    page(c, FULL, 2.35)
    k = 0.9
    for x, name, col, say in ((3.45, "++", XTB, "room for both ends"), (10.2, "+−", WARN, "the ends bump")):
        atoms = flat(chain(name), 0, 4, 2)
        y = 2.9
        low = sum(p[1] for _, p in atoms) / 5
        mid = sum(p[0] for _, p in atoms) / 5
        ends = [(x + k * (atoms[i][1][0] - mid), y + k * (atoms[i][1][1] - low)) for i in (0, 4)]
        for p in ends:
            c.circle(p, 1.7 * k, color=col, width=0.8, fill=tint(col, 0.9), layer=0)
        spots = molecule(c, atoms, (x, y), scale=k, size=1.0)
        d = far(name)
        assert abs(ends[1][0] - ends[0][0] - k * d) < 1e-6 and abs(spots[0][0] - ends[0][0]) < 0.2
        foot = 0.55
        for p in ends:
            c.segment((p[0], p[1] - 0.35), (p[0], foot), color=GREY, width=0.6, dash="dotted")
        c.arrow((x, foot), (ends[0][0], foot), color=GREY, width=0.8)
        c.arrow((x, foot), (ends[1][0], foot), color=GREY, width=0.8)
        words(c, x, 0.2, f"{d:.2f} Å")
        words(c, x, 5.7, " ".join(name))
        words(c, x, 5.25, say, color=col)
