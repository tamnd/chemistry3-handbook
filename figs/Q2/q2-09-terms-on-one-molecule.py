"""Q2, Chapter 9, fig:spr-terms-butane. Butane with one stretch, one bend, one twist and one far pair."""

from _q2_09 import (EXACT, FIELD, FULL, GRADIENT, HYBRID, MARK, atan2, bonds_of, cos, degrees, dist, molecule, np, page, radians,
                    shape, sin, spring, turned, words)

from chb.figlib import figure


@figure("q2-09-terms-on-one-molecule", size=(FULL, 3.0), kind="molecule-3d",
        alt="A model of butane in space, bent into the shape with a twist of 60 degrees. A spring lies along one bond of two carbon "
            "atoms and has the name stretch. An arc between two bonds has the name bend. A curved arrow around the middle bond has the "
            "name twist. A dashed line between two hydrogen atoms of the two ends has the name far pair.")
def fig(c):
    page(c, FULL, 3.0)
    raw = shape("butane-60")
    near = {i: [j for b in bonds_of(raw) if i in b for j in b if j != i] for i in range(len(raw))}
    ends = [i for i, (s, _) in enumerate(raw) if s == "C" and sum(raw[j][0] == "C" for j in near[i]) == 1]
    first, last = ends
    second, third = (next(j for j in near[i] if raw[j][0] == "C") for i in ends)
    atoms = turned(raw, second, third, first)
    at = molecule(c, atoms, (6.6, 2.55), scale=1.5, turn=14, tilt=-16, size=0.75, middle=False)
    far = min(((i, j) for i in near[first] for j in near[last] if raw[i][0] == raw[j][0] == "H"), key=lambda p: dist(raw[p[0]][1], raw[p[1]][1]))
    gap = 100 * dist(raw[far[0]][1], raw[far[1]][1])
    assert round(gap) == 232, gap
    p, q, u, v = (np.array(at[i]) for i in (first, second, third, last))
    side = np.array([(v - u)[1], -(v - u)[0]]) / np.linalg.norm(v - u)
    a, b = u + 0.18 * (v - u) + 0.42 * side, u + 0.82 * (v - u) + 0.42 * side
    spring(c, a, b, color=HYBRID, width=1.2, turns=7)
    words(c, *(u + 0.5 * (v - u) + 0.75 * side), "stretch", pos="right", color=HYBRID)
    lean = [degrees(atan2(*(w - q)[::-1])) for w in (u, p)]
    c.arc(q, 0.85, lean[0], lean[1], color=EXACT, width=1.4)
    words(c, q[0] + 0.72, q[1] + 0.85, "bend", pos="right", color=EXACT)
    m = (q + u) / 2
    ring = [(m[0] + 0.2 * cos(radians(d)), m[1] + 0.62 * sin(radians(d))) for d in range(-60, 236, 8)]
    c.path(ring, color=FIELD, width=1.4, arrow="->", layer=MARK)
    words(c, m[0], m[1] - 0.95, "twist", color=FIELD)
    g, h = (np.array(at[i]) for i in far)
    c.path([g + 0.09 * (h - g), h - 0.09 * (h - g)], color=GRADIENT, width=1.3, dash="dashed", arrow="<->")
    words(c, *((g + h) / 2 + np.array([0, 0.32])), "far pair", color=GRADIENT)
