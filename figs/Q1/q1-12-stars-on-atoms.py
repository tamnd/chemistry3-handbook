"""Q1, Chapter 12, fig:huc-stars-on-atoms. Stars on every second atom: naphthalene and the branch work, azulene does not."""

from _q1_12 import AZUL, AZUL_XY, FULL, KINETIC, MARK, NAPH, NAPH_XY, SQUARE, TMM, TMM_XY, lines, math, np, page, put, sticks

from chb.figlib import figure


def stars(n, bonds):
    """Two colours by walking from atom to atom round the edge, and the bonds between equal neighbours."""
    edge = [b for b in bonds if b != (3, 4) or bonds is not AZUL]
    s, todo = {0: 1}, [0]
    while todo:
        i = todo.pop(0)
        for a, b in edge:
            if i in (a, b):
                j = b if a == i else a
                if j not in s:
                    s[j] = 1 - s[i]
                    todo.append(j)
    return [s[i] for i in range(n)], [b for b in bonds if s[b[0]] == s[b[1]]]


def star(c, p, r=0.24):
    q = [(p[0] + (r if k % 2 == 0 else 0.42 * r) * math.cos(math.radians(90 + 36 * k)), p[1] + (r if k % 2 == 0 else 0.42 * r) * math.sin(math.radians(90 + 36 * k))) for k in range(10)]
    c.polygon(q, color=SQUARE, fill=SQUARE, width=0.5, layer=MARK)


@figure("q1-12-stars-on-atoms", size=(FULL, 2.35), kind="structure",
        alt="Three molecules with stars on every second atom. Naphthalene has five atoms with a star and five without. The branch of four atoms has three with a star around one without. In "
            "azulene a red bond joins two neighbours that are equal.")
def starred(c):
    page(c, FULL, 2.35)
    for bonds, n, xy, at, s, words, stars_, bad in ((NAPH, 10, NAPH_XY, (2.4, 3.75), 1.15, ("5 stars, 5 without",), 5, 0), (TMM, 4, TMM_XY, (6.75, 3.45), 1.35, ("3 stars, 1 without",), 3, 0),
                                                    (AZUL, 10, AZUL_XY, (10.95, 3.75), 1.15, ("two equal neighbours",), None, 1)):
        st, wrong = stars(n, bonds)
        if n == 4:
            st = [1 - v for v in st]
        assert (len(wrong) > 0) == bool(bad) and (stars_ is None or sum(st) == stars_), (st, wrong)
        mid = np.mean(xy, axis=0) if n == 10 else (0, 0)
        p = put([(a - mid[0], b - mid[1]) for a, b in xy], at, s)
        sticks(c, p, bonds, width=1.5)
        if bad:
            assert len(wrong) == 1, wrong
            c.segment(p[wrong[0][0]], p[wrong[0][1]], color=KINETIC, width=4.5)
        for q, v in zip(p, st, strict=True):
            if v:
                c.circle(q, 0.27, color=None, fill="white", layer=MARK)
                star(c, q)
            else:
                c.circle(q, 0.13, color="ink", width=1.0, fill="white", layer=MARK)
        lines(c, at[0], 1.0, *words, color=KINETIC if bad else "ink")
