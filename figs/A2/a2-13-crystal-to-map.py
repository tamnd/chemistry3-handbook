"""A2, Chapter 13, fig:wrg-crystal-map. From a crystal in a beam to spots, to a map of the electrons, to atoms."""

from _a2_13 import CARBON, FULL, GREY, INFRARED, INK, RIGHT, STRUT, elements, figure, math, np, page, tint


@figure("a2-13-crystal-to-map", size=(FULL, 2.0), aspect="auto", kind="apparatus",
        alt="Four pictures with arrows between them. A crystal on a thin holder in a beam. A square with dark spots of several "
            "sizes in rows. A map with rings like hills. The same map with six atoms and their bonds in the hills. Between the second and "
            "the third picture stands the word calculation.")
def crystal_to_map(c):
    page(c, FULL, 2.0)
    at = [1.45 + 3.52 * k for k in range(4)]
    for x, words in zip(at, ("crystal", "spots", "map of electrons", "atoms"), strict=True):
        c.rounded_rect(x - 1.35, 1.15, x + 1.35, 3.95, 0.1, color=GREY, width=0.7, fill="white")
        c.text((x, 0.4), STRUT + words)
    for a in at[:3]:
        c.arrow((a + 1.42, 2.55), (a + 2.08, 2.55), color="ink", width=1.4)
    c.text((at[1] + 1.76, 4.55), STRUT + "calculation", color=RIGHT)
    x = at[0]
    c.segment((x - 1.3, 2.9), (x + 1.3, 2.9), color=INFRARED, width=1.6)
    c.segment((x, 1.2), (x, 2.55), color="ink", width=1.2)
    c.polygon([(x - 0.16, 2.5), (x + 0.12, 2.42), (x + 0.2, 3.2), (x - 0.05, 3.45), (x - 0.22, 3.2)], color="ink", width=0.8, fill=tint(CARBON, 0.7))
    x, rng = at[1], np.random.default_rng(5)
    for i in range(-3, 4):
        for j in range(-3, 4):
            if (i, j) != (0, 0) and abs(0.36 * i + 0.09 * j) < 1.2:
                c.circle((x + 0.36 * i + 0.09 * j, 2.55 + 0.36 * j), 0.02 + 0.085 * rng.random(), color=None, fill=INK)
    c.circle((x, 2.55), 0.14, color=GREY, width=0.8, fill="white")
    flat = [(-0.75, -0.45), (0.0, -0.05), (0.72, -0.5), (0.05, 0.62), (-0.62, 0.5), (0.8, 0.45)]
    tall = [1, 1, 1.3, 1, 1.3, 1]
    for x, balls in ((at[2], False), (at[3], True)):
        for (u, v), h in zip(flat, tall, strict=True):
            for r in (0.32, 0.24, 0.16, 0.08):
                c.circle((x + u, 2.55 + v), r * math.sqrt(h), color=tint(RIGHT, 0.35), width=0.6, fill=tint(RIGHT, 0.45 + 1.4 * r))
        if balls:
            here = {k: (x + p[0], 2.55 + p[1]) for k, p in enumerate(flat)}
            for a, b in ((0, 1), (1, 2), (1, 3), (3, 4), (3, 5)):
                c.segment(here[a], here[b], color="ink", width=1.6)
            for k, p in here.items():
                elements.atom(c, p, "O" if tall[k] > 1 else "C", 0.13, "none")
