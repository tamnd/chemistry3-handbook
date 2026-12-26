"""F6, Chapter 10, fig:dye-why-holds. The same dye before a fibre of wool and a fibre of cotton: many places that hold, and few."""

from _f6_10 import FULL, GREY, INK, SOURCE, TODAY, VIOLET, bold, box, figure, math, page, say, tint


def ball(c, x, y, held):
    """One particle of the dye: a violet ball with a plus sign."""
    c.circle((x, y), 0.27, n=40, color=INK if held else GREY, fill=tint(VIOLET, 0.35 if held else 0.65), width=1.0)
    say(c, x, y, "+", color="white" if held else INK, size="small")


@figure("f6-10-why-colour-holds", size=(FULL, 2.8), aspect="auto", kind="particles",
        alt="Two frames with ten violet balls each. Left, wool: a fibre with nine places marked with a minus sign; eight balls sit on such places and two swim in the water. Right, cotton: a smooth fibre with two such places; two balls sit "
            "there and eight swim in the water. A green mark says: today.")
def holds(c):
    page(c, FULL, 2.8)
    water = (((1.2, 5.35), (4.6, 5.1)), ((0.9, 4.9), (1.9, 5.45), (3.0, 4.65), (3.75, 5.35), (4.75, 4.8), (5.6, 5.4), (2.1, 4.1), (5.5, 4.05)))
    places = ([0.5 + 0.68 * k for k in range(9)], [1.45, 4.5])
    for f, (name, words) in enumerate((("wool", "many places that hold"), ("cotton", "few places that hold"))):
        x0 = 0.1 + 6.75 * f
        box(c, x0, 0.75, x0 + 6.45, 6.0, GREY, "#F1F7FB", 1.0)
        top = lambda u: 2.75 + 0.14 * math.sin(2.1 * u)
        us = [0.06 + 6.33 * k / 60 for k in range(61)]
        c.polygon([(x0 + u, top(u)) for u in us] + [(x0 + u, 0.8) for u in reversed(us)], color="#8B7B5E", fill="#F3E9D2", width=1.4)
        say(c, x0 + 3.2, 1.45, bold(name), size="normalsize")
        for k, u in enumerate(places[f]):
            c.polygon([(x0 + u - 0.17, top(u) - 0.32), (x0 + u + 0.17, top(u) - 0.32), (x0 + u + 0.17, top(u) + 0.02), (x0 + u - 0.17, top(u) + 0.02)], color=SOURCE, fill=tint(SOURCE, 0.7), width=0.9)
            say(c, x0 + u, top(u) - 0.15, "$-$", color=SOURCE)
            if not (f == 0 and k == 5):
                ball(c, x0 + u, top(u) + 0.31, True)
        for u, v in water[f]:
            ball(c, x0 + u, v, False)
        say(c, x0 + 3.2, 0.4, words)
    say(c, 6.7, 6.65, "what we know today", color=TODAY)
    c.circle((4.85, 6.65), 0.1, color=TODAY, fill="white", width=1.5)
    assert len(places[0]) - 1 + len(water[0]) == len(places[1]) + len(water[1]) == 10
