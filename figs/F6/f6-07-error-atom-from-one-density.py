"""F6, Chapter 7, fig:krl-error. The vapour of mercury gives one bar; only the compounds show the brick."""

from _f6_07 import AIR, FULL, GREY, INK, INKS, SLIP, TODAY, box, figure, page, say, tint


assert round(6.976 * AIR) == 201


@figure("f6-07-error-atom-from-one-density", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="On the left a bar of the height 201 for the free vapour, and beside it the same bar cut in one, two and four parts by dashed "
            "lines, each with a question mark. On the right three compounds of mercury: calomel, corrosive sublimate and the "
            "iodide. Each has one brick of 200 for mercury, and over it the other element: 35.5, 71 and 254.")
def error_atom_from_one_density(c):
    page(c, FULL, 2.75)
    ink = INKS["Hg"]
    Y = lambda m: 1.35 + 0.0103 * m
    c.segment((0.1, Y(0)), (6.1, Y(0)), color=GREY, width=1.2)
    c.segment((7.3, Y(0)), (13.4, Y(0)), color=GREY, width=1.2)
    box(c, 0.45, Y(0), 1.45, Y(201), tint(ink, 0.55), ink, 1.4)
    say(c, 0.95, Y(100), "201")
    say(c, 0.95, 0.95, "weighed", color=INK)
    for k, n in enumerate((1, 2, 4)):
        x = 2.45 + 1.25 * k
        box(c, x, Y(0), x + 0.95, Y(201), tint(ink, 0.88), ink, 1.0)
        for q in range(1, n):
            c.segment((x, Y(201 * q / n)), (x + 0.95, Y(201 * q / n)), color=SLIP, width=1.4, dash="dashed")
        say(c, x + 0.47, Y(201 / n / 2), f"{201 / n:g}" if n < 4 else "50", color=SLIP)
        say(c, x + 0.47, 0.95, f"{n}?", color=SLIP)
    say(c, 0.1, 6.5, "the free vapour", pos="right", color=INK, size="normalsize")
    say(c, 0.1, 5.95, "cut into how many parts?", pos="right", color=SLIP)
    say(c, 3.1, 0.4, "one bar tells nothing about it", color=GREY)
    for k, (name, element, v) in enumerate((("calomel", "Cl", 35.5), ("sublimate", "Cl", 71), ("iodide", "X", 254))):
        x = 7.65 + 2.0 * k
        box(c, x, Y(0), x + 1.2, Y(200), tint(ink, 0.55), ink, 1.4)
        say(c, x + 0.6, Y(100), "200")
        box(c, x, Y(200), x + 1.2, Y(200 + v), "white", GREY, 0.9)
        if v > 60:
            say(c, x + 0.6, Y(200 + v / 2), f"{v:g}", color=GREY)
        else:
            say(c, x + 1.3, Y(200 + v / 2), f"{v:g}", pos="right", color=GREY)
        say(c, x + 0.6, 0.95, name, color=INK)
    say(c, 7.3, 6.5, "three compounds", pos="right", color=INK, size="normalsize")
    say(c, 10.35, 0.4, "the smallest share is a whole 200", color=TODAY)
