"""O3, Chapter 9, fig:cuh-amine-flips. Two chairs that turn into each other, and the product of each."""

from _o3_09 import A_INK, B_INK, C_INK, PA, PB, both, math, np, page, say

from chb.figlib import FULL, figure

def chair(turn=-13.0, tilt=14.0):
    """The six corners of an ideal chair on the page with the ends of the upright and the outward bond, for bonds of length 1; corner 0
    is the one at the right."""
    r, t = math.sqrt(8 / 9), math.radians(tilt)
    flat = lambda p: np.array([p[0], p[2] * math.cos(t) + p[1] * math.sin(t)])
    out = []
    for k in range(6):
        a, s = math.radians(-60 * k + turn), 1 if k % 2 == 0 else -1
        u = np.array([math.cos(a), math.sin(a), 0])
        p = r * u + (0, 0, s / 6)
        out.append((flat(p), flat((0, 0, s)), flat(r * u - (0, 0, s / 3))))
    return out


@figure("o3-09-amine-flips-and-reacts", size=(FULL, 3.3), kind="structure",
        alt="Four chairs of a ring of six with a nitrogen atom in one corner. Top left, the methyl group points outward and the lone pair "
            "is upright. Top right, the methyl group is upright and the lone pair points outward. A balance stands between them. An arrow "
            "with the partner Z goes down from each. Bottom left, Z is upright. Bottom right, Z points outward.")
def views(c):
    page(c, FULL, 3.3)
    corners, S = chair(), 1.15


    def draw(x, y, up, out):
        o = np.array([x, y])
        p = [o + S * q[0] for q in corners]
        n = p[0]
        for k in range(6):
            a, b = p[k], p[(k + 1) % 6]
            d = (b - a) / np.linalg.norm(b - a)
            c.segment(a + (0.24 * d if k == 0 else 0), b - (0.24 * d if k == 5 else 0), color="ink", width=1.3)
        say(c, *n, r"$\mathrm{N}$" if "Z" not in (up, out) else r"$\mathrm{N^+}$")
        for name, way in ((up, corners[0][1]), (out, corners[0][2])):
            w = way / np.linalg.norm(way)
            if name == "pair":
                for s in (-0.07, 0.07):
                    c.circle(n + 0.42 * w + s * np.array([-w[1], w[0]]), 0.04, n=24, fill="ink", color=None)
                continue
            ink = {"CH3": A_INK if way is corners[0][2] else B_INK, "Z": C_INK}[name]
            c.segment(n + 0.26 * w, n + 0.9 * w, color=ink, width=1.6)
            t = {"CH3": r"$\mathrm{CH_3}$", "Z": r"$\mathrm{Z}$"}[name]
            c.text(tuple(n + 0.9 * w), t, pos="above" if way is corners[0][1] else "right", color=ink, gap=1.5)


    L, Q, TOP, LOW = 2.6, 9.2, 6.15, 1.75
    draw(L, TOP, "pair", "CH3")
    draw(Q, TOP, "CH3", "pair")
    draw(L, LOW, "Z", "CH3")
    draw(Q, LOW, "CH3", "Z")
    both(c, (6.0, 6.15), 1.1, 0.75)
    say(c, 6.5, 6.6, "fast", color="mutedtext")
    say(c, L, 7.95, r"A: methyl outward, common", color=A_INK)
    say(c, Q, 7.95, r"B: methyl upright, rare", color=B_INK)
    for x, ink in ((L, A_INK), (Q, B_INK)):
        c.arrow((x, 5.0), (x, 3.5), color=ink, width=1.2)
        say(c, x + 0.25, 4.3, "+ Z, slow", pos="right", color="mutedtext")
    say(c, L, 0.45, PA + ": Z upright", color=A_INK)
    say(c, Q, 0.45, PB + ": Z outward", color=B_INK)
