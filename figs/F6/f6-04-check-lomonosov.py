"""F6, Chapter 4, fig:phg-check-lomonosov. Three pairs of weighings of one glass, a, b and c."""

from _f6_04 import FULL, GREY, POWDER, SOURCE, figure, glass, ingot, page, say, smooth


@figure("f6-04-check-lomonosov", size=(FULL, 2.15), aspect="auto", kind="drawing",
        alt="Three frames. a: tin alone before, tin with white powder after. b: the closed glass before the fire, the closed glass "
            "after the fire. c: the closed glass after the fire, the same glass opened, with an arrow that goes into the neck. "
            "Between the two things of each frame stands a sign of comparison with a question mark.")
def check_lomonosov(c):
    page(c, FULL, 2.15)
    for k, name in enumerate("abc"):
        x0 = 0.1 + 4.45 * k
        c.rounded_rect(x0, 0.1, x0 + 4.3, 5.35, 0.12, color=GREY, width=0.8, fill="white")
        say(c, x0 + 0.35, 4.95, rf"\textbf{{{name}}}", size="large", color=SOURCE)
        say(c, x0 + 2.15, 2.5, "?", size="Large", color=SOURCE)
        a, b = x0 + 1.12, x0 + 3.2
        if name == "a":
            ingot(c, a, 1.75, 1.2, 0.4)
            ingot(c, b, 1.75, 1.2, 0.4)
            c.polygon(smooth([(b - 0.6, 2.13), (b - 0.3, 2.42), (b, 2.3), (b + 0.3, 2.46), (b + 0.6, 2.22), (b, 2.12), (b - 0.6, 2.13)]), color=POWDER, fill="white", width=1.0)
            left, right = ["tin,", "before"], ["tin and calx,", "after"]
        elif name == "b":
            glass(c, a, 2.45, 0.8)
            glass(c, b, 2.45, 0.8, skin=True)
            left, right = ["closed,", "before"], ["closed,", "after the fire"]
        else:
            glass(c, a, 2.45, 0.8, skin=True)
            glass(c, b, 2.45, 0.8, "open", skin=True)
            c.path([(b + 0.85, 4.6), (b + 0.12, 4.5), (b, 3.5)], color=SOURCE, width=1.4, arrow="->", smooth=True)
            left, right = ["closed,", "after the fire"], ["the same,", "opened"]
        say(c, a, 1.05, left)
        say(c, b, 1.05, right)
