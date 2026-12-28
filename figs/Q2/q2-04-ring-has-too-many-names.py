"""Q2, Chapter 4, fig:min-ring-names. The ring of cyclohexane has 18 names for 12 free numbers."""
from _q2_04 import BAD, FULL, HYBRID, SLOPE, STRUT, ball, card, figure, lines, math, np, page, table, tint


@figure("q2-04-ring-has-too-many-names", size=(FULL, 2.2), kind="drawing",
        alt="Left, six carbon atoms in a ring in the shape of a chair. One bond is blue, one angle is marked red, and a green round arrow turns about another bond. Right, a table: 6 lengths, 6 angles and 6 twists are 18 names, 12 are free, and 6 follow from the others.")
def drawing(c):
    page(c, FULL, 2.2)
    p = [np.array(q) for q in ((1.0, 2.2), (2.5, 1.55), (4.3, 2.1), (5.7, 3.35), (4.2, 4.0), (2.4, 3.45))]
    for i in range(6):
        c.segment(p[i], p[(i + 1) % 6], color=HYBRID if i == 3 else "ink", width=3.2 if i == 3 else 2.0)
    m = (p[3] + p[4]) / 2
    c.text(m + (0.35, 0.35), STRUT + "length", pos="right", gap=0, color=HYBRID)
    a, b = (np.degrees(math.atan2(*(p[k] - p[5])[::-1])) % 360 for k in (0, 4))
    c.arc(p[5], 0.62, a, b + 360 if b < a else b, color=BAD, width=1.8)
    assert (b - a) % 360 < 180
    c.text(p[5] + (0.4, -0.95), STRUT + "angle", pos="center", gap=0, color=BAD)
    m = (p[1] + p[2]) / 2
    c.path([m + (0.16 * math.cos(s), 0.42 * math.sin(s)) for s in np.linspace(-2.3, 2.6, 30)], color=SLOPE, width=1.8, arrow="->")
    c.text(m + (0.2, -0.65), STRUT + "twist", pos="right", gap=0, color=SLOPE)
    for q in p:
        ball(c, q, "C", 0.3)
    card(c, 8.0, 0.55, 13.1, 5.15, color="ink", fill=tint("#D97706", 0.93))
    body = [["lengths", "6"], ["angles", "6"], ["twists", "6"], ["names", "18"], ["free: $3 \\times 6 - 6$", "12"], ["follow from the others", "6"]]
    table(c, 8.15, 4.95, (3.8, 1.0), body, h=0.7, head=False, lines_at=(3, 5), colors={(0, 0): HYBRID, (1, 0): BAD, (2, 0): SLOPE})
