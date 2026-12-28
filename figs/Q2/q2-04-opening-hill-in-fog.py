"""Q2, Chapter 4, fig:min-opening. A hiker with a lamp on a slope at night, and a village below that she cannot see."""
from _q2_04 import FULL, MARK, figure, lines, math, np, page, pl, tint

NIGHT = "#1E293B"


def ground(x):
    """The height of the land over the page: a hollow by the hiker, a hill, and the lowest place with the village."""
    return 3.55 + 1.7 * math.tanh((3.4 - x) / 1.5) + 0.75 * math.exp(-((x - 7.4) / 1.0) ** 2) - 0.55 * math.exp(-((x - 10.4) / 1.5) ** 2)


@figure("q2-04-opening-hill-in-fog", size=(FULL, 2.7), kind="drawing",
        alt="A night picture of a mountain from the side. At the left a hiker stands on the slope with a lamp. The lamp lights one metre of ground before her feet. Below the slope there is a small hollow, then a hill, and behind the hill a village in the lowest place. "
            "Fog hides all but the ground in the light.")
def drawing(c):
    page(c, FULL, 2.7)
    xs = np.linspace(0.1, 13.3, 200)
    top = [(x, ground(x)) for x in xs]
    c.polygon([(0.1, 0.15), (13.3, 0.15), (13.3, 6.7), (0.1, 6.7)], color=None, fill=tint(NIGHT, 0.45))
    c.polygon([(0.1, 0.15), *top, (13.3, 0.15)], color=None, fill=tint(NIGHT, 0.2))
    c.path(top, color="#64748B", width=1.0)
    # the village: three houses with a lit window
    for x, s in ((9.8, 0.3), (10.45, 0.36), (11.1, 0.28)):
        y = min(ground(x - s), ground(x + s)) - 0.02
        c.polygon([(x - s, y), (x + s, y), (x + s, y + 1.3 * s), (x, y + 2.2 * s), (x - s, y + 1.3 * s)], color="#94A3B8", fill=tint(NIGHT, 0.3), width=0.8)
        c.polygon([(x - 0.07, y + 0.35 * s), (x + 0.07, y + 0.35 * s), (x + 0.07, y + 0.95 * s), (x - 0.07, y + 0.95 * s)], color=None, fill="#FCD34D")
    # fog: long pale strips
    for x0, x1, y in ((5.2, 13.2, 3.55), (4.2, 11.6, 4.15), (6.6, 13.2, 4.75), (0.2, 7.4, 5.55), (5.0, 12.4, 5.3), (0.2, 4.4, 6.2), (6.8, 13.2, 6.1), (7.6, 12.9, 2.95)):
        c.rounded_rect(x0, y - 0.17, x1, y + 0.17, 0.17, color=None, fill="#E2E8F0", opacity=0.33, layer=MARK)
    # the lamp and the piece of ground that it lights
    x = 2.0
    hand = pl.person(c, (x, ground(x)), 1.45, arm=-10, color="white")
    lit = [(u, ground(u)) for u in np.linspace(x + 0.15, x + 1.15, 20)]
    c.polygon([hand, *lit], color=None, fill="#FDE68A", opacity=0.75)
    c.path(lit, color="#FBBF24", width=2.4)
    c.point(hand, color="#FBBF24", r=3.0)
    lines(c, 6.0, 1.45, "one metre of light", color="white")
    c.arrow((4.35, 1.6), (x + 1.05, ground(x + 0.85) - 0.18), color="white", width=1.0)
    lines(c, 10.45, 1.0, "the lowest place", color="white")
