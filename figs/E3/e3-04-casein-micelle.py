"""E3, Chapter 4, fig:egg-micelle. A casein micelle, cut open. Drawn as an idea."""

from _e3_04 import DARK, FILL, FULL, INK, PLATE, PROTEIN, figure, lines, math, page, random, wave, words

X, Y, R = 4.0, 3.4, 2.35
SALT = "#6D5BA6"


@figure("e3-04-casein-micelle", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A large ball, cut open. Inside are many short wavy red chains and small violet squares, lumps of calcium phosphate. "
            "Around the ball stands a thin layer of dark hair, kappa-casein, with minus signs at its ends.")
def ball(c):
    page(c, FULL, 2.7)
    rng = random.Random(8)
    c.circle((X, Y), R, color=PROTEIN, fill=FILL["protein"], width=1.8, layer=PLATE)
    for j in range(-5, 6):
        for i in range(-5, 6):
            x, y = X + 0.44 * (i + 0.5 * (j % 2)), Y + 0.4 * j
            if math.hypot(x - X, y - Y) < R - 0.36:
                a = rng.uniform(0, math.pi)
                c.path(wave((x - 0.26 * math.cos(a), y - 0.26 * math.sin(a)), (x + 0.26 * math.cos(a), y + 0.26 * math.sin(a)), 0.09, 1.3, rng.uniform(0, 6), 24), color=PROTEIN, width=1.2)
    for k in range(17):
        r, a = R * 0.88 * math.sqrt((k + 0.6) / 17.5), 2.39996 * k
        x, y = X + r * math.cos(a), Y + r * math.sin(a)
        c.polygon([(x - 0.11, y - 0.11), (x + 0.11, y - 0.11), (x + 0.11, y + 0.11), (x - 0.11, y + 0.11)], color=INK, fill=SALT, width=0.7)
    for k in range(56):
        a = 2 * math.pi * k / 56
        c.path([(X + (R + 0.34 * t / 8) * math.cos(a + 0.05 * math.sin(t)), Y + (R + 0.34 * t / 8) * math.sin(a + 0.05 * math.sin(t))) for t in range(9)], color=DARK, width=1.2)
        if k % 4 == 0:
            c.text((X + (R + 0.52) * math.cos(a), Y + (R + 0.52) * math.sin(a)), "$-$")
    for y, target, text in ((5.6, (X + 1.95, 5.3), ("hair of kappa-casein,", "with minus charges")), (3.6, (X + 1.55, 3.55), ("casein chains",)), (1.8, (X + 1.3, 1.95), ("lumps of calcium", "phosphate"))):
        c.segment((7.7, y), target, color=INK, width=0.8)
        lines(c, 7.85, y, text)
    words(c, 13.3, 0.35, "drawn as an idea", pos="left", color="mutedtext")
