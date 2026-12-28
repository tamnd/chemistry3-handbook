"""T4, Chapter 10, fig:ole-opening-one-gas-six-things. Ethene in the middle and six things of a day around it."""

from _t4_10 import ETHENE, FULL, GOOD, GREY, MASS, METAL, arrow, figure, math, molecule, page, tint, words

H = 3.5


def bag(c, x, y):
    c.polygon([(x - 0.6, y - 0.75), (x + 0.6, y - 0.75), (x + 0.72, y + 0.35), (x - 0.72, y + 0.35)], fill=tint(METAL, 0.85), color="ink", width=1.1)
    for s in (-1, 1):
        c.path([(x + s * 0.36 + 0.2 * math.cos(math.pi * k / 16), y + 0.35 + 0.42 * math.sin(math.pi * k / 16)) for k in range(17)], color="ink", width=1.1)


def pipe(c, x, y):
    for dx in (-0.55, 0.55):
        c.rounded_rect(x + dx - 0.2, y - 0.6 if dx < 0 else y - 0.6, x + dx + 0.2, y + 0.6, 0.05, fill=tint(GREY, 0.75), color="ink", width=1.0)
    c.path([(x - 0.55 - 0.55 * math.cos(math.pi * k / 20) * 0 + 0.55 * (1 - math.cos(math.pi * k / 20)), y - 0.6 - 0.55 * math.sin(math.pi * k / 20)) for k in range(21)], color="ink", width=11)
    c.path([(x - 0.55 + 0.55 * (1 - math.cos(math.pi * k / 20)), y - 0.6 - 0.55 * math.sin(math.pi * k / 20)) for k in range(21)], color=tint(GREY, 0.75), width=9)


def can(c, x, y):
    c.rounded_rect(x - 0.6, y - 0.75, x + 0.6, y + 0.5, 0.12, fill=tint("#2F6FB0", 0.7), color="ink", width=1.1)
    c.polygon([(x + 0.15, y + 0.5), (x + 0.45, y + 0.5), (x + 0.45, y + 0.75), (x + 0.15, y + 0.75)], fill="#ffffff", color="ink", width=1.0)
    c.path([(x - 0.4, y + 0.5), (x - 0.4, y + 0.72), (x + 0.02, y + 0.72), (x + 0.02, y + 0.5)], color="ink", width=1.1)
    c.path([(x - 0.35 + 0.035 * k, y - 0.15 + 0.1 * math.sin(k * 0.6)) for k in range(21)], color="#ffffff", width=1.8)


def fleece(c, x, y):
    c.polygon([(x - 0.42, y + 0.62), (x - 0.9, y + 0.1), (x - 0.62, y - 0.12), (x - 0.45, y + 0.05), (x - 0.45, y - 0.75), (x + 0.45, y - 0.75), (x + 0.45, y + 0.05), (x + 0.62, y - 0.12),
               (x + 0.9, y + 0.1), (x + 0.42, y + 0.62), (x, y + 0.45)], fill=tint(GOOD, 0.65), color="ink", width=1.1)
    c.segment((x, y + 0.45), (x, y - 0.75), color="ink", width=0.9)


def glue(c, x, y):
    c.rounded_rect(x - 0.4, y - 0.8, x + 0.4, y + 0.25, 0.1, fill="#ffffff", color="ink", width=1.1)
    c.polygon([(x - 0.3, y + 0.25), (x + 0.3, y + 0.25), (x + 0.08, y + 0.75), (x - 0.08, y + 0.75)], fill=tint("#8F5B00", 0.5), color="ink", width=1.0)
    c.segment((x - 0.4, y - 0.15), (x + 0.4, y - 0.15), color="ink", width=0.8)
    c.segment((x - 0.4, y - 0.5), (x + 0.4, y - 0.5), color="ink", width=0.8)


def cup(c, x, y):
    c.polygon([(x - 0.38, y - 0.75), (x + 0.38, y - 0.75), (x + 0.55, y + 0.55), (x - 0.55, y + 0.55)], fill="#ffffff", color="ink", width=1.1)
    c.rounded_rect(x - 0.62, y + 0.5, x + 0.62, y + 0.68, 0.08, fill="#ffffff", color="ink", width=1.1)
    for a, b in ((-0.2, 0.2), (0.15, 0.3), (0.0, -0.1), (-0.15, -0.45), (0.2, -0.35), (0.3, 0.02)):
        c.circle((x + a, y + b), 0.07, n=16, color=GREY, width=0.6)


@figure("t4-10-opening-one-gas-six-things", size=(FULL, H), kind="drawing",
        alt="Ethene in the middle and six things round it: a bag, a pipe under a sink, a can of coolant, a fleece, a bottle of white glue and a foam cup. "
            "Words at the arrows say what came to the ethene: more ethene, chlorine, oxygen and water, benzene, acetic acid and oxygen.")
def views(c):
    page(c, FULL, H)
    x0, y0 = 6.73, 4.45
    c.circle((x0, y0), 1.28, n=72, fill=tint(GOOD, 0.9), color=GOOD, width=1.2)
    molecule(c, x0, y0 + 0.12, *ETHENE, s=0.62)
    words(c, x0, y0 - 0.85, "ethene", colour=GOOD)
    things = [(1.55, 7.35, bag, "bag", (3.95, 7.0), "more ethene"), (6.73, 7.75, pipe, "hard pipe", (7.0, 6.2), "chlorine"),
              (11.9, 7.35, can, "coolant", (8.95, 7.05), ["oxygen,", "then water"]), (1.55, 1.75, cup, "foam cup", (3.4, 3.4), "benzene"),
              (6.73, 1.55, glue, "white glue", (7.0, 2.72), ["acetic acid", "and oxygen"]), (11.9, 1.75, fleece, "fleece", (9.35, 1.8), ["oxygen, water,", "then an acid"])]
    for x, y, draw, name, at, what in things:
        d = math.hypot(x - x0, y - y0)
        u, v = (x - x0) / d, (y - y0) / d
        end = d - (1.25 if abs(u) > 0.2 else (1.2 if v > 0 else 0.85))
        arrow(c, [(x0 + 1.4 * u, y0 + 1.4 * v), (x0 + end * u, y0 + end * v)], colour=MASS, width=1.4)
        draw(c, x, y)
        words(c, x if abs(u) > 0.2 else x - 1.75, y - 1.15 if abs(u) > 0.2 else y, name)
        words(c, *at, what, colour=MASS, **({"pos": "right"} if abs(u) < 0.2 else {}))
