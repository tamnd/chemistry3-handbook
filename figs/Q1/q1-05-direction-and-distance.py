"""Q1, Chapter 5, fig:hat-direction-and-distance. A place in space with the two angles of its direction and its distance."""

from _q1_05 import INK, KINETIC, PLUS, POTENTIAL, WIDE, axes3, math, np, page, proton, spot, text

from chb.figlib import figure

H = 2.65
AT, K, VIEW = (4.9, 2.1), 3.6, (28, 20)
T, F = math.radians(42), math.radians(62)


def place(t, f, r=1.0):
    return np.array([r * math.sin(t) * math.cos(f), r * math.sin(t) * math.sin(f), r * math.cos(t)])


@figure("q1-05-direction-and-distance", size=(WIDE, H), kind="drawing",
        alt="Three axes x, y and z with a nucleus in the centre. An arrow of the length r goes to a place P up and to the right. A red arc from the z axis to the arrow is the angle theta. A green arc on the floor from the x axis to "
            "the shadow of the arrow is the angle phi. Dashed lines lead from P down to the floor.")
def direction(c):
    page(c, WIDE, H)
    at = lambda p: spot(p, AT, K, VIEW)
    axes3(c, AT, K, 1.05, view=VIEW, back=0.4)
    p = place(T, F)
    foot = np.array([p[0], p[1], 0.0])
    c.path([at(p), at(foot), at((0, 0, 0))], color=INK, width=0.7, dash="dashed")
    c.arrow(at((0, 0, 0)), at(p), color=PLUS, width=1.8)
    c.path([at(place(t, F, 0.5)) for t in np.linspace(0, T, 40)], color=KINETIC, width=1.4, arrow="->")
    c.path([at(place(math.pi / 2, f, 0.45)) for f in np.linspace(0, F, 40)], color=POTENTIAL, width=1.4, arrow="->")
    c.point(at(p), color=INK, r=2.4)
    proton(c, *AT, r=0.15)
    text(c, *at(p), "P", INK, "above right", gap=3, size="normalsize")
    text(c, *at(0.62 * p), "$r$", PLUS, "below right", gap=2, size="normalsize")
    text(c, *at(place(T / 2, F, 0.6)), r"$\theta$", KINETIC, gap=0, size="normalsize")
    text(c, *at(place(math.pi / 2, 0.34 * F, 0.62)), r"$\varphi$", POTENTIAL, gap=0, size="normalsize")
