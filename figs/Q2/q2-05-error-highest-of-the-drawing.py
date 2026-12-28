"""Q2, Chapter 5, fig:sad-error-top. The top of a line read as a thing, and the same line with a push."""
from _q2_05 import BAD, FULL, GOOD, STRUT, bead, box, card, figure, lines, np, page

X = np.linspace(0, 1, 301)


def way(u):
    """An invented way with two passes and a hollow between them."""
    return 0.25 - 0.25 * u + 2.0 * np.exp(-((u - 0.33) / 0.095) ** 2) + 1.55 * np.exp(-((u - 0.68) / 0.095) ** 2) + 0.55 * np.exp(-((u - 0.5) / 0.12) ** 2)


@figure("q2-05-error-highest-of-the-drawing", size=(FULL, 3.4), aspect="auto", kind="energy-profile",
        alt="The same line twice, with two tops and a hollow between them. Above, both tops and the hollow carry a name tag like three things: X, Y and Z. Below, a ball lies on the first top and in the hollow. Red arrows lead from the top down to both sides: it is lost. Green arrows lead back into the hollow: it comes back.")
def chart(c):
    page(c, FULL, 3.4)
    z = way(X)
    tops = [i for i in range(1, 300) if z[i] > z[i - 1] and z[i] > z[i + 1]]
    pits = [i for i in range(1, 300) if z[i] < z[i - 1] and z[i] < z[i + 1] and 0.4 < X[i] < 0.6]
    assert len(tops) == 2 and len(pits) == 1
    a, b, m = tops[0], tops[1], pits[0]
    for y0, right in ((4.6, False), (0.35, True)):
        card(c, 0.15, y0 - 0.2, 13.25, y0 + 3.85, color=GOOD if right else BAD)

        def at(i, up=0.0, y0=y0):
            return (0.6 + 9.0 * X[i], y0 + 0.15 + 1.05 * z[i] + up)

        c.path([at(i) for i in range(301)], color="ink", width=2.4)
        if not right:
            for i, name in ((a, "X"), (m, "Y"), (b, "Z")):
                x, y = at(i)
                box(c, x - 0.3, y + 0.25, x + 0.3, y + 0.8, name, color=BAD)
            lines(c, 11.5, y0 + 2.7, "“Three things,", "one after", "the other.”", color=BAD)
        else:
            for i in (a, m):
                bead(c, np.array(at(i)) + (0, 0.24), 0.2)
            for s in (1, -1):
                p = [np.array(at(a + s * k)) + (0.12 * s, 0.22) for k in range(12, 34 if s < 0 else 25)]
                c.path(p[:-1], color=BAD, width=2.0)
                c.arrow(p[-3], p[-1], color=BAD, width=2.0)
                p = [np.array(at(m + s * k)) + (0, 0.42) for k in range(25, 9, -1)]
                c.path(p[:-1], color=GOOD, width=2.0)
                c.arrow(p[-3], p[-1], color=GOOD, width=2.0)
            c.text((at(a)[0], at(a)[1] + 0.85), STRUT + "it is lost", gap=0, color=BAD)
            c.text((at(m)[0] + 0.1, at(m)[1] + 1.5), STRUT + "it comes back", gap=0, color=GOOD)
            lines(c, 11.5, y0 + 2.7, "One thing in a", "hollow, and two", "tops to cross", color=GOOD)
