"""M3, Chapter 5, fig:idx-summary. Six small pictures: four lines, index, map, second limit, shape, choice. Map and tube from map-of-solids."""

from _propmap import (
    BACK,
    FULL,
    LOAD,
    METAL,
    RIGHT,
    SOLID,
    WOOD,
    WRONG,
    card,
    figure,
    guide,
    hook,
    page,
    paper,
    pole,
    say,
    tint,
)


@figure("m3-05-summary-choosing", size=(FULL, 3.6), kind="drawing",
        alt="Six small pictures. The job in four lines: function, limit, aim, free. The index: the free size is taken out and the root of the modulus over the density stays. The map with a line that moves up to the left. The second limit: two bars, the longer one counts. "
            "The shape: a full rod and a wider tube. The choice: a reason, a doubt.")
def summary(c):
    page(c, FULL, 3.6)
    names = ("four lines", "index", "map", "second limit", "shape", "choice")
    boxes = [(0.2 + 4.45 * (k % 3), 4.7 if k < 3 else 0.2, 4.4 + 4.45 * (k % 3), 8.95 if k < 3 else 4.45) for k in range(6)]
    for b, words in zip(boxes, names, strict=True):
        card(c, *b, r=0.1)
        say(c, (b[0] + b[2]) / 2, b[3] - 0.4, rf"\textbf{{{words}}}")
    pole(c, 0.75, 3.85, 7.4, sag=0.25, thick=0.12, push=0.55)
    say(c, 2.3, 6.2, "function, limit,", "aim, and what is free")
    c.text((6.75, 7.35), r"$m = \mathrm{job}\times\dfrac{\rho}{E^{1/2}}$")
    say(c, 6.75, 6.05, "take out the free size:", "1, 1/2 or 1/3", color="ink")
    at = paper(c, (9.6, 5.35, 13.0, 8.2), (0.1, 20), (1, 2000), fine=False, words=False)
    for k in ("St", "Al", "Pi", "CF", "PC", "Ao"):
        c.circle(at(SOLID[k]["rho"], SOLID[k]["E"]), 0.07, color=None, fill=SOLID[k]["ink"])
    guide(c, at, 2, (7.86, 200), METAL, 1.0, dash="dashed")
    guide(c, at, 2, (0.46, 9.2), WOOD, 1.8)
    say(c, 11.3, 5.02, "up and to the left")
    for y, long, ink, word in ((2.9, 2.2, LOAD, "stiff"), (2.2, 2.8, WRONG, "strong")):
        c.polygon([(0.75, y - 0.2), (0.75 + long, y - 0.2), (0.75 + long, y + 0.2), (0.75, y + 0.2)], color=ink, width=1.0, fill=tint(ink, 0.6), layer=BACK)
        say(c, 0.9, y, word, pos="right")
    say(c, 2.3, 1.2, "the larger mass counts")
    c.circle((5.7, 2.5), 0.62, color=METAL, width=1.0, fill=tint(METAL, 0.5))
    c.circle((7.75, 2.5), 0.81, color=METAL, width=1.0, fill=tint(METAL, 0.5))
    c.circle((7.75, 2.5), 0.73, color=METAL, width=1.0, fill="white")
    say(c, 6.75, 1.2, "far from the middle,", "a third of the mass")
    for y, word in ((3.0, "the reason"), (2.35, "the price"), (1.7, "the doubt")):
        hook(c, 10.0, y, 0.14)
        say(c, 10.35, y, word, pos="right", color=RIGHT)
    say(c, 11.2, 0.9, "written down")
