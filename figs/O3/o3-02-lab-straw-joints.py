"""O3, Chapter 2: lab straw joints."""

from _o3_02_draw import FULL, page, GREY, IN, math, np, straws, wire, words, figure


@figure("o3-02-lab-straw-joints", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="Four steps. First, the paper protractor: a line of 10 centimetres to the right of the point O, a point 10 above "
            "O and 3.5 to the left, and the angle of 109.5 degrees. Second, a joint from wire with two taped ends. Third, "
            "four straws with three joints, laid out as a flat zigzag. Fourth, the same chain curled up on the table, with an "
            "arrow over the gap between its two ends.")
def lab_straw_joints(c):
    page(c, FULL, 3.55)
    A = 109.5
    def go(x, y, turns, side, start):
        p, a = [(x, y)], start
        for t in [*turns, 0]:
            p.append((p[-1][0] + side * math.cos(math.radians(a)), p[-1][1] + side * math.sin(math.radians(a))))
            a += t
        return p
    c.segment((6.73, 0.3), (6.73, 8.8), color="muted", width=0.5)
    c.segment((0.3, 4.6), (13.1, 4.6), color="muted", width=0.5)
    for n, x, y, name in ((1, 0.35, 8.65, "the paper protractor"), (2, 7.0, 8.65, "a joint"), (3, 0.35, 4.25, "four sides, flat on the table"), (4, 7.0, 4.25, "the gap at its smallest")):
        words(c, x, y, str(n), IN, pos="right")
        words(c, x + 0.4, y, name, pos="right")
    o, k = (2.5, 5.45), 0.245
    top = (o[0] - 3.5 * k, o[1] + 10 * k)
    c.segment(o, (o[0] + 10 * k, o[1]), color="ink", width=1.6)
    c.segment(o, (o[0], o[1] + 10 * k), color="mutedtext", width=0.9, dash="dashed")
    c.segment((o[0], top[1]), top, color="mutedtext", width=0.9, dash="dashed")
    c.segment(o, (o[0] + 1.12 * (top[0] - o[0]), o[1] + 1.12 * (top[1] - o[1])), color="ink", width=1.6)
    c.arc(o, 0.6, 0, A, color=IN, width=1.1)
    words(c, o[0] + 0.62, o[1] + 0.55, "109.5°", IN, pos="right")
    words(c, o[0] - 0.22, o[1] - 0.2, "O")
    words(c, o[0] + 5 * k, o[1] - 0.28, "10", "mutedtext")
    words(c, o[0] + 0.12, o[1] + 6 * k, "10", "mutedtext", pos="right")
    words(c, (o[0] + top[0]) / 2, top[1] + 0.27, "3.5", "mutedtext")
    o = np.array([9.7, 5.75])
    e, f = np.array([1.0, 0.0]), np.array([math.cos(math.radians(A)), math.sin(math.radians(A))])
    wire(c, o, o + e, o + f, reach=2.2, width=2.4)
    for u in (e, f):
        n = np.array([-u[1], u[0]]) * 0.13
        a, b = o + 1.7 * u, o + 2.3 * u
        c.polygon([a + n, b + n, b - n, a - n], fill="white", color=GREY, width=1.0)
    words(c, 10.8, 5.42, "4.5", "mutedtext")
    words(c, 9.12, 6.75, "4.5", "mutedtext", pos="left")
    c.segment((10.1, 7.55), (9.2, 7.72), color="mutedtext", width=0.7)
    words(c, 10.2, 7.5, "end bent back,", "mutedtext", pos="right")
    words(c, 10.2, 7.08, "tape round it", "mutedtext", pos="right")
    straws(c, go(1.05, 1.6, [-70.5, 70.5, -70.5], 1.42, 35.25), cut=0.2, close=False)
    p = go(9.0, 1.05, [70.5, 70.5, 70.5], 1.55, 0)
    straws(c, p, cut=0.2, close=False)
    c.arrow(p[0], p[-1], color="#BE123C", width=1.3, both=True)
    words(c, (p[0][0] + p[-1][0]) / 2 - 0.2, (p[0][1] + p[-1][1]) / 2 - 0.02, "gap", "#BE123C", pos="left")
    words(c, 11.55, 1.2, "one side", "mutedtext", pos="right")
    words(c, 11.55, 0.8, "about 11", "mutedtext", pos="right")
