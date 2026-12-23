"""A2, Chapter 7, fig:shi-ring-in-space. Benzene in space with field lines of the ring current. The moving figure is ring-current-turn."""

from _a2_07 import ALIEN, FULL, PROTON, STRUT, field_line, figure, math, molecules, np, page, tint

from chb.figlib import models

TURN, TILT, SCALE = 12.0, 22.0, 0.95


@figure("a2-07-ring-in-space", size=(FULL, 3.0), aspect="auto", kind="molecule-3d",
        alt="Benzene in space as balls and sticks, seen from a little above. In six planes closed field lines go down through the ring "
            "and come up outside at the hydrogens. One mark above and one below the middle stand for places where a proton is shielded.")
def ring_in_space(c):
    page(c, FULL, 3.0)
    at = (6.73, 3.85)

    def place(p):
        q = models.view(p, TURN, TILT)
        f = models.EYE / (models.EYE - q[2])
        return (at[0] + SCALE * f * q[0], at[1] + SCALE * f * q[1]), float(q[2])

    more = []
    for k in range(6):
        a = math.radians(60 * k)
        for start in (1.0, 1.24):
            pts = [(r * math.cos(a), y, r * math.sin(a)) for r, y in field_line(start, step=0.1)]
            for i in range(0, len(pts) - 1, 4):
                piece = pts[i:i + 5]
                xy = [place(p)[0] for p in piece]
                z = float(np.mean([place(p)[1] for p in piece]))
                far = z < -0.6
                more.append((z, lambda xy=xy, far=far: c.path(xy, color=tint(ALIEN, 0.55) if far else ALIEN, width=0.9 if far else 1.2)))
            m = len(pts) // 2
            if start == 1.0:
                (p, z), (q, _) = place(pts[m - 3]), place(pts[m + 3])
                more.append((z + 0.01, lambda p=p, q=q: c.arrow(p, q, color=ALIEN, width=1.2)))
    marks = {}
    for y in (1.75, -1.75):
        p, z = place((0, y, 0))
        marks[y] = p
        more.append((z, lambda p=p: c.circle(p, 0.17, color=PROTON, fill="white", width=1.8)))
    models.molecule(c, molecules.structure("structures/benzene.yaml"), TURN, TILT, SCALE, at, more=more)
    c.text((0.2, 6.9), STRUT + "shielded: above and below", color=PROTON, pos="right", gap=0)
    c.segment((3.95, 6.75), (marks[1.75][0] - 0.2, marks[1.75][1] + 0.12), color=PROTON, width=0.7)
    c.text((13.2, 0.6), STRUT + "less shielded: outside, in the plane", color=ALIEN, pos="left", gap=0)
