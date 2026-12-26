"""O3, Chapter 12: crowd that does not fit."""

from _o3_12_draw import FULL, page, ACID, model, np, tint, words, figure


@figure("o3-12-crowd-that-does-not-fit", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Three square boxes with an edge of 10 angstroms. In the left one is a single circle. The middle one holds 33 "
            "circles of the size of water, close together. In the right one 120 circles lie over each other, and no space is "
            "left.")
def crowd_that_does_not_fit(c):
    page(c, FULL, 2.5)
    g = np.random.default_rng(3)
    for j, (title, sub, n) in enumerate((("1 mol/L", "0.6 on the average", 1), ("55 mol/L", "33: water", 33), ("200 mol/L", "120: they do not fit", 120))):
        x0, s = 0.55 + 4.4 * j, 3.7
        c.polygon([(x0, 1.0), (x0 + s, 1.0), (x0 + s, 1.0 + s), (x0, 1.0 + s)], fill="white", color="ink", width=0.9, layer=1)
        places = [np.array([4.2, 6.1, 5.0])] if n == 1 else []
        gap, tries = 2.7 if n < 100 else 0.9, 0
        while len(places) < n:
            p = 1.4 + 7.2 * g.random(3)
            tries += 1
            if tries > 3000:
                gap, tries = gap * 0.98, 0
            if all(np.linalg.norm(p - q) >= gap for q in places):
                places.append(p)
        for k, p in enumerate(sorted(places, key=lambda q: q[2])):
            far = 1 - p[2] / 10
            c.circle((x0 + s * p[0] / 10, 1.0 + s * p[1] / 10), 0.14 * s, fill=tint("#1D4ED8" if n < 100 else ACID, 0.25 + 0.5 * far), color="#1D4ED8" if n < 100 else ACID, width=0.6, layer=2)
        words(c, x0 + s / 2, 5.65, title)
        words(c, x0 + s / 2, 5.15, sub, "mutedtext")
    c.segment((0.55, 0.65), (4.25, 0.65), color="ink", width=0.8)
    for x in (0.55, 4.25):
        c.segment((x, 0.55), (x, 0.75), color="ink", width=0.8)
    words(c, 2.4, 0.3, "10 Å")
    model(c, 13.4, 0.3)
