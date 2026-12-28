"""Q2, Chapter 8, fig:sur-check-smooth-or-pieces. Five tasks, each with a small drawing."""
from _q2_08 import FULL, PLUS, SEA, card, el, figure, ion, lines, math, page, water


def chain(c, x, y, n, end="O", s=0.34):
    """A zigzag with n corners and a red dot at its end."""
    pts = [(x + s * i, y + (0.12 if i % 2 else -0.12)) for i in range(n + 1)]
    c.path(pts, color="ink", width=1.4)
    c.circle(pts[-1], 0.1, color=el.colour(end), fill=el.colour(end))
    return pts


@figure("q2-08-check-smooth-or-pieces", size=(FULL, 3.4), kind="drawing",
        alt="Five rows with a number, a small drawing and a task. 1: put six alcohols in order by how well they go into water. 2: which of two similar acids is stronger. 3: the gain of a fluoride ion. 4: how water stands around an ion in the mean. 5: a proton that passes through a water molecule.")
def chart(c):
    page(c, FULL, 3.4)
    words = ("Put six alcohols in order: who goes into water best?", "Which of two similar acids is stronger, and by how much?", "What does a fluoride ion gain in water?",
             "How does water stand around an ion, in the mean?", "A proton passes through a water molecule. How high is the hill?")
    for i, w in enumerate(words):
        y = 7.75 - 1.72 * i
        card(c, 0.1, y - 0.77, 13.35, y + 0.77)
        lines(c, 0.45, y, str(i + 1), color="muted")
        lines(c, 3.75, y, w, pos="right")
    y = 7.75
    chain(c, 0.95, y + 0.3, 2)
    chain(c, 2.0, y + 0.3, 3)
    chain(c, 0.95, y - 0.35, 5)
    y -= 1.72
    for x, n in ((1.0, 2), (2.25, 3)):
        p = chain(c, x, y, n)[-1]
        c.segment(p, (p[0], p[1] - 0.38), color="ink", width=1.2)
        c.circle((p[0], p[1] - 0.38), 0.1, color=el.colour("O"), fill=el.colour("O"))
    y -= 1.72
    ion(c, (2.1, y), 0.42, "-", symbol=r"$\mathrm{F}^-$")
    y -= 1.72
    ion(c, (2.1, y), 0.2, "-")
    for k in range(6):
        a = math.radians(60 * k)
        water(c, (2.1 + 0.85 * math.cos(a), y + 0.5 * math.sin(a)), 60 * k + 180, 0.33)
    y -= 1.72
    water(c, (2.1, y), 37.75, 0.5)
    for x in (1.0, 3.2):
        c.circle((x, y), 0.2, color=el.colour("O"), fill=el.colour("O"))
    c.circle((1.42, y), 0.11, color=PLUS, fill="white", width=1.2)
    c.arrow((1.55, y), (1.84, y), color=PLUS, width=1.2)
    c.arrow((2.33, y), (2.95, y), color=PLUS, width=1.2)
